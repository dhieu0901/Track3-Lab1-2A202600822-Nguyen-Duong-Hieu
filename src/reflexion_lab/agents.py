from __future__ import annotations
import time
from dataclasses import dataclass
from typing import Literal
from .mock_runtime import FAILURE_MODE_BY_QID, actor_answer, evaluator, reflector
from .schemas import AttemptTrace, QAExample, ReflectionEntry, RunRecord

@dataclass
class BaseAgent:
    agent_type: Literal["react", "reflexion"]
    max_attempts: int = 1
    
    def run(self, example: QAExample) -> RunRecord:
        reflection_memory: list[str] = []
        reflections: list[ReflectionEntry] = []
        traces: list[AttemptTrace] = []
        
        final_answer = ""
        final_score = 0
        
        for attempt_id in range(1, self.max_attempts + 1):
            # 1. Gọi Actor
            start_time = time.time()
            answer, actor_tokens = actor_answer(example, attempt_id, self.agent_type, reflection_memory)
            actor_latency = int((time.time() - start_time) * 1000)
            
            # 2. Gọi Evaluator
            start_time = time.time()
            judge, eval_tokens = evaluator(example, answer)
            eval_latency = int((time.time() - start_time) * 1000)
            
            total_attempt_tokens = actor_tokens + eval_tokens
            total_attempt_latency = actor_latency + eval_latency
            
            trace = AttemptTrace(
                attempt_id=attempt_id, 
                answer=answer, 
                score=judge.score, 
                reason=judge.reason, 
                token_estimate=total_attempt_tokens, 
                latency_ms=total_attempt_latency
            )
            
            final_answer = answer
            final_score = judge.score
            
            if judge.score == 1:
                traces.append(trace)
                break
            
            # 3. Logic Reflexion
            if self.agent_type == "reflexion" and attempt_id < self.max_attempts:
                start_time = time.time()
                reflection, ref_tokens = reflector(example, attempt_id, judge)
                ref_latency = int((time.time() - start_time) * 1000)
                
                trace.token_estimate += ref_tokens
                trace.latency_ms += ref_latency
                trace.reflection = reflection
                
                reflections.append(reflection)
                
                # Cập nhật memory
                memory_str = (
                    f"Attempt {attempt_id} failed.\n"
                    f"Reason: {reflection.failure_reason}\n"
                    f"Lesson learned: {reflection.lesson}\n"
                    f"Strategy for next time: {reflection.next_strategy}"
                )
                reflection_memory.append(memory_str)
                
            traces.append(trace)
            
        total_tokens = sum(t.token_estimate for t in traces)
        total_latency = sum(t.latency_ms for t in traces)
        if final_score == 1:
            failure_mode = "none"
        else:
            reason_text = (reflections[-1].failure_reason.lower() if reflections else judge.reason.lower())
            if "drift" in reason_text or "wrong entity" in reason_text:
                failure_mode = "entity_drift"
            elif "hop" in reason_text or "missing" in reason_text:
                failure_mode = "incomplete_multi_hop"
            elif "loop" in reason_text:
                failure_mode = "looping"
            else:
                failure_mode = "wrong_final_answer"
        
        return RunRecord(
            qid=example.qid, 
            question=example.question, 
            gold_answer=example.gold_answer, 
            agent_type=self.agent_type, 
            predicted_answer=final_answer, 
            is_correct=bool(final_score), 
            attempts=len(traces), 
            token_estimate=total_tokens, 
            latency_ms=total_latency, 
            failure_mode=failure_mode, 
            reflections=reflections, 
            traces=traces
        )

class ReActAgent(BaseAgent):
    def __init__(self) -> None:
        super().__init__(agent_type="react", max_attempts=1)

class ReflexionAgent(BaseAgent):
    def __init__(self, max_attempts: int = 3) -> None:
        super().__init__(agent_type="reflexion", max_attempts=max_attempts)
