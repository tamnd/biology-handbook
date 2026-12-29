---
title: Tóm tắt
source: content/F6-programming-for-biologists/11-dice/summary.md
source_hash: "ae1727fa"
translator: agent:f6-ch11
reviewed_by: ""
---

- Máy tính không biết gieo. Nó tính ra các số giả ngẫu nhiên theo một quy tắc, từ trạng thái mà nó giữ. Trong Go, `rand.New(rand.NewPCG(seed, 1))` tạo một bộ sinh, và `IntN(6)+1` gieo một con xúc xắc (@sec:a-machine-that-cannot-throw).
- Số mầm đặt trạng thái đầu tiên. Cùng số mầm cho cùng hàng số. Hãy chọn nó trước khi thấy kết quả, in nó cạnh kết quả, và tạo bộ sinh một lần cho cả chương trình (@sec:the-seed-of-the-dice).
- Một chương trình có ngẫu nhiên được kiểm thử với số mầm cố định, nhiều lần gieo, và giới hạn cách số mong đợi bốn độ lệch chuẩn về mỗi phía. Phần không phụ thuộc vào ngẫu nhiên thì kiểm thử chính xác (@sec:does-the-dice-program-work).
- `Shuffle` trên một bản sao, rồi lấy `k` giá trị đầu, là rút không trả lại. `xs[dice.IntN(len(xs))]`, lặp đi lặp lại, là rút có trả lại (@sec:samples-from-a-list).
- *Bootstrap* rút nhiều mẫu rút lại từ mẫu và xem các kết quả của chúng phân tán ra sao. 95 phần trăm ở giữa của 10 000 số trung bình đã xếp thứ tự làm thành một khoảng. Phương sai của trung bình *bootstrap* là $s^2/n$ (@sec:the-bootstrap-interval).
- Nó sai khi có ít giá trị, với giá trị lớn nhất, khi các giá trị không độc lập, và khi mẫu bị lệch. Thêm vòng không chữa được điều nào trong số đó (@sec:when-the-bootstrap-fails).
- Số lần gieo nhiều gấp một trăm làm tỉ lệ trúng vững gấp mười (@sec:dice-across-scales).

@fig:f6-11-summary đặt cả chương lên một bức hình. Chương 12, Một thế giới nhỏ, trao những con xúc xắc này cho cả một quần thể.

::: figure fig:f6-11-summary {fig=f6-11-summary width=1 alt="Ba bức hình. Gieo: số mầm, vẽ thành một hạt mang số 11, và năm con xúc xắc trên một thân cây. Rút lại: một ô có bốn con chim cánh cụt và mũi tên sang ô thứ hai, trong đó một con đứng hai lần và một con vắng mặt. Xem độ phân tán: một ngọn đồi với dấu ngoặc ghi 95 phần trăm. Bên dưới là bốn lời cảnh báo: quá ít giá trị, giá trị lớn nhất, một con chim nhiều lần, mẫu bị lệch."}
Hãy che các chữ đi và nói mỗi phần làm gì. Rồi nêu một ví dụ cho từng lời trong bốn lời cảnh báo.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| số giả ngẫu nhiên, bộ sinh | @sec:a-machine-that-cannot-throw |
| số mầm | @sec:the-seed-of-the-dice |
| *bootstrap*, mẫu rút lại | @sec:the-bootstrap-interval |

## Nhớ lại

Gập sách lại và trả lời trên giấy. Các câu hỏi này quay về những chương trước và về F4.

::: check chk:f6-11-recall
1. `copy` làm điều gì mà `again := xs` không làm? (Chương 5, Nhiều thứ cùng lúc.)
2. Vì sao bạn viết ra đáp số mong muốn của một bài kiểm thử trước khi chạy nó? (Chương 6, Kiểm thử.)
3. Bạn làm gì với một hàng trong bảng bị thiếu khối lượng của con chim? (Chương 7, Tệp và bảng.)
4. Sai số chuẩn của một số trung bình thay đổi ra sao khi mẫu lớn gấp bốn? (Tập F4.)
5. Mẫu ngẫu nhiên khác phân bổ ngẫu nhiên ở điểm nào? (Tập F4.)
:::
