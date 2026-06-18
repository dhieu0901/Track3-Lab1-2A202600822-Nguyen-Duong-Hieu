# Lab 16 Benchmark Report

## Metadata
- Dataset: hotpot_dev_distractor_v1.json
- Mode: mock
- Records: 200
- Agents: react, reflexion

## Summary
| Metric | ReAct | Reflexion | Delta |
|---|---:|---:|---:|
| EM | 0.77 | 0.88 | 0.11 |
| Avg attempts | 1 | 1.39 | 0.39 |
| Avg token estimate | 1944.05 | 3463.81 | 1519.76 |
| Avg latency (ms) | 2582.06 | 4438.17 | 1856.11 |

## Failure modes
```json
{
  "none": 165,
  "wrong_final_answer": 31,
  "incomplete_multi_hop": 2,
  "entity_drift": 2
}
```

## Extensions implemented
- structured_evaluator
- reflection_memory
- benchmark_report_json
- mock_mode_for_autograding

## Discussion
Báo cáo Phân tích Benchmark ReAct vs Reflexion:

1. Hiệu suất (Accuracy & EM): Reflexion cải thiện độ chính xác đáng kể, tăng EM từ 77% (ReAct) lên 88% (+11%). Sự cải thiện này chứng minh cơ chế tự đánh giá (Evaluator) và rút kinh nghiệm (Reflector) hoạt động rất hiệu quả, đặc biệt trong việc khắc phục những câu hỏi đòi hỏi suy luận phức tạp.

2. Đánh đổi Chi phí & Hiệu năng: Đổi lại mức tăng 11% EM, Reflexion tiêu tốn trung bình 1.39 lần thử (tăng 0.39 attempts) cho mỗi câu hỏi. Điều này dẫn đến lượng token sử dụng tăng mạnh (+1519.76 tokens/câu) và thời gian phản hồi (latency) chậm hơn (+1856.11 ms). Tuy nhiên, nếu ứng dụng ưu tiên độ chính xác tuyệt đối (như y tế, luật), sự đánh đổi này là hoàn toàn xứng đáng.

3. Phân tích Failure Modes: Dù Reflexion rất mạnh, hệ thống vẫn ghi nhận 31 ca 'wrong_final_answer', 2 ca 'incomplete_multi_hop' và 2 ca 'entity_drift'. Reflection memory cực kỳ hữu ích để ngăn ngừa lỗi entity_drift (giúp Agent không bị mất tập trung giữa các bước nhảy), nhưng giới hạn lớn nhất hiện tại nằm ở chất lượng của Evaluator: Nếu Evaluator chấm sai hoặc thiếu ngữ cảnh sâu, Agent sẽ không thể tự sửa lỗi (dẫn đến wrong_final_answer). Hướng phát triển tương lai có thể là nâng cấp Evaluator hoặc cấp thêm bộ nhớ ngoài.
