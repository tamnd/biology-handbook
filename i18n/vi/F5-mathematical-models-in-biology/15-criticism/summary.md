---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/15-criticism/summary.md
source_hash: "98fac668"
translator: agent:f5-ch15
reviewed_by: ""
---

@fig:f5-15-summary gói chương này trong bốn bức tranh.

::: figure fig:f5-15-summary {fig=f5-15-summary width=1 alt="Bốn khung. Khung a: một đồ thị phần dư trong đó các chấm đi xuống và cắt qua đường số không. Khung b: một đường thẳng đi qua các chấm ở bên trái một vạch đứng, và các chấm mới ở bên phải rời khỏi đường ấy. Khung c: một con số bị đẩy đi một chút, một cột kết quả lớn lên nhiều còn cột kia gần như không nhúc nhích. Khung d: hai đường cong trùng nhau ở bên trái và tách ra ở bên phải, có một chấm ở chỗ chúng cách xa nhau."}
Bốn câu hỏi cho một mô hình khớp với dữ liệu. (a) Các chỗ sai có khuôn mẫu không? (b) Nó có đúng với dữ liệu mà nó chưa thấy không? (c) Kết quả dựa vào con số nào? (d) Đối thủ nói khác ở đâu?
:::

Phép khớp coi dạng của mô hình là điều hiển nhiên, còn phê phán đem dạng ấy ra xét xử (@def:f5-15-model-criticism). Một sự ăn khớp chỉ được tính là phép thử nếu nó có thể đã trượt. Quy tắc đồng hồ cho đúng mọi số trung bình của 11 040 chiếc que phân chia, và bất kì quy tắc nào cho một dòng đứng yên cũng làm được thế (@sec:rods-that-divide-in-a-channel).

Phần dư là giá trị đo được trừ giá trị của mô hình. Dải nằm ngang cho thấy không còn gì phải giải thích, cái dốc là một tác động bị bỏ sót, cái bát là độ cong sai, và cái quạt là độ phân tán tăng dần (@def:f5-15-residual-plot). Quy tắc đồng hồ để lại một cái dốc đi xuống và quy tắc thước đo để lại một cái dốc đi lên (@sec:residuals-with-a-pattern).

Mức sai nhỏ trên dữ liệu đã thấy có thể là nhờ có nhiều tham số. Hãy để riêng cả đơn vị trước khi khớp, và hỏi những điều mà phép khớp không dùng. Quy tắc đồng hồ để các dòng trôi xa nhau 3,6 lần trong 68 thế hệ. Độ phân tán đo được vẫn ở 1,17 (@sec:data-the-fit-has-not-seen).

Độ nhạy so sánh thay đổi của kết quả với thay đổi của một con số, cả hai tính bằng phần trăm (@def:f5-15-sensitivity-analysis). Thêm một phần trăm vào hệ số của quy tắc đồng hồ làm chiều dài gấp đôi sau 70 thế hệ. Những lựa chọn, như loại tế bào nào ra, cũng phải được đem ra thử (@sec:sensitive-to-one-percent).

Một đối thủ tốt có cơ chế khác và không có nhiều tham số hơn. Quy tắc cộng thêm nói $L_d = L_b + \Delta$. Nó giữ chiều dài ở $L^* = f \Delta/(1 - f)$ và nhân mỗi khoảng lệch với $f$, khoảng một nửa (@der:f5-15-steady-length). Nó đã nói trước đường trở về của các tế bào dài mà không cần khớp lại (@sec:a-rival-with-another-mechanism).

Hai cơ chế có thể cho cùng một quy tắc. Phép đo phân định là phép đo mà ở đó chúng bất đồng. Khi nguồn protein phân chia lên xuống, chiều dài lúc phân chia lên xuống theo còn lúc bắt đầu sao chép DNA thì không (@ev:f5-15-swinging-supply). Vụ án chưa khép lại (@sec:the-measurement-that-decides).

Từ một phân tử đến một đàn chim, các câu hỏi vẫn như nhau: phép khớp đã dùng gì, và nó chưa thấy gì (@sec:criticism-across-scales)? Khớp tốt không phải là bằng chứng chắc chắn, và kẻ sống sót là kẻ chưa bị bác bỏ (@sec:criticism-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| phê phán mô hình | @sec:rods-that-divide-in-a-channel |
| đồ thị phần dư | @sec:residuals-with-a-pattern |
| phân tích độ nhạy | @sec:sensitive-to-one-percent |

## Kí hiệu

| Kí hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $L_b$ | chiều dài của tế bào lúc mới sinh | @sec:rods-that-divide-in-a-channel |
| $L_d$ | chiều dài của tế bào lúc phân chia | @sec:rods-that-divide-in-a-channel |
| $f$ | phần chiều dài mà tế bào con được theo dõi nhận | @sec:rods-that-divide-in-a-channel |
| $c$ | hệ số dài ra của tế bào từ lúc sinh đến lúc phân chia | @sec:rods-that-divide-in-a-channel |
| $S$ | chiều dài cố định mà ở đó tế bào có thước đo phân chia | @sec:residuals-with-a-pattern |
| $s$ | độ nhạy của một kết quả đối với một tham số | @sec:sensitive-to-one-percent |
| $\Delta$ | đoạn dài thêm của tế bào theo quy tắc cộng thêm | @sec:a-rival-with-another-mechanism |
| $n$ | số thế hệ | @sec:a-rival-with-another-mechanism |
| $L^*$ | chiều dài lúc mới sinh khi đứng yên | @sec:a-rival-with-another-mechanism |

## Nhớ lại

Ba câu cuối trở lại các chương trước.

::: check chk:f5-15-recall
1. Khi nào sự ăn khớp giữa mô hình và dữ liệu không phải là phép thử?
2. Phần dư là gì?
3. Một cái bát trong đồ thị phần dư cho bạn biết điều gì?
4. Vì sao một mô hình có nhiều tham số hơn lại có thể làm kém hơn trên dữ liệu mới?
5. Độ nhạy của một kết quả đối với một tham số so sánh cái gì?
6. Quy tắc cộng thêm nói gì về chiều dài lúc phân chia, và khoảng lệch của chiều dài lúc mới sinh ra sao?
7. Điều gì làm cho một phép đo trở thành phép đo phân định?
8. Độ dốc của một quy tắc tại điểm bất động cho bạn biết điều gì? (Chương 2, Những bước rời rạc.)
9. Phương pháp bình phương tối thiểu làm cho cái gì nhỏ? (Chương 14, Khớp mô hình với dữ liệu.)
10. Biến trạng thái và tham số khác nhau ở chỗ nào? (Chương 1, Mô hình dùng để làm gì.)
:::
