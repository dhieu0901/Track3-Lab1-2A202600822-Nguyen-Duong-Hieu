# Lab 16 Benchmark Report

## Metadata
- Dataset: hotpot_dev_distractor_v1.json
- Mode: mock
- Records: 200
- Agents: react, reflexion

## Summary
| Metric | ReAct | Reflexion | Delta |
|---|---:|---:|---:|
| EM | 0.77 | 0.89 | 0.12 |
| Avg attempts | 1 | 1.37 | 0.37 |
| Avg token estimate | 1944.19 | 3384.51 | 1440.32 |
| Avg latency (ms) | 14129.55 | 12605.17 | -1524.38 |

## Failure modes
```json
{
  "none": 166,
  "wrong_final_answer": 29,
  "entity_drift": 2,
  "incomplete_multi_hop": 3
}
```

## Extensions implemented
- structured_evaluator
- reflection_memory
- benchmark_report_json
- mock_mode_for_autograding

## Discussion
Reflexion helps when the first attempt stops after the first hop or drifts to a wrong second-hop entity. The tradeoff is higher attempts, token cost, and latency. In a real report, students should explain when the reflection memory was useful, which failure modes remained, and whether evaluator quality limited gains.
