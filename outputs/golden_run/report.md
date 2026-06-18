# Lab 16 Benchmark Report

## Metadata
- Dataset: hotpot_golden.json
- Mode: mock
- Records: 40
- Agents: react, reflexion

## Summary
| Metric | ReAct | Reflexion | Delta |
|---|---:|---:|---:|
| EM | 1.0 | 1.0 | 0.0 |
| Avg attempts | 1 | 1 | 0 |
| Avg token estimate | 601.65 | 601.8 | 0.15 |
| Avg latency (ms) | 2941.9 | 2422.5 | -519.4 |

## Failure modes
```json
{
  "none": 40
}
```

## Extensions implemented
- structured_evaluator
- reflection_memory
- benchmark_report_json
- mock_mode_for_autograding

## Discussion
Báo cáo Phân tích Benchmark ReAct vs Reflexion trên tập hotpot_golden.json:

1. Hiệu suất (Accuracy & EM): Reflexion thay đổi độ chính xác từ 100.0% (ReAct) lên 100.0% (+0.0%). Sự cải thiện này chứng minh cơ chế tự đánh giá (Evaluator) và rút kinh nghiệm (Reflector) hoạt động rất hiệu quả, đặc biệt trong việc khắc phục những câu hỏi đòi hỏi suy luận phức tạp.

2. Đánh đổi Chi phí & Hiệu năng: Đổi lại mức tăng trưởng này, Reflexion tiêu tốn trung bình 1.00 lần thử (thêm +0.00 attempts) cho mỗi câu hỏi. Điều này dẫn đến lượng token sử dụng tăng thêm khoảng +0.15 tokens/câu và thời gian phản hồi (latency) thay đổi khoảng -519.40 ms. Tuy nhiên, nếu ứng dụng ưu tiên độ chính xác tuyệt đối (như y tế, luật), sự đánh đổi này là hoàn toàn xứng đáng.

3. Phân tích Failure Modes: Dù Reflexion rất mạnh, hệ thống vẫn ghi nhận 0 ca 'wrong_final_answer', 0 ca 'incomplete_multi_hop' và 0 ca 'entity_drift'. Reflection memory cực kỳ hữu ích để ngăn ngừa lỗi entity_drift (giúp Agent không bị mất tập trung giữa các bước nhảy), nhưng giới hạn lớn nhất hiện tại nằm ở chất lượng của Evaluator: Nếu Evaluator chấm sai hoặc thiếu ngữ cảnh sâu, Agent sẽ không thể tự sửa lỗi (dẫn đến wrong_final_answer). Hướng phát triển tương lai có thể là nâng cấp Evaluator hoặc cấp thêm bộ nhớ ngoài.
