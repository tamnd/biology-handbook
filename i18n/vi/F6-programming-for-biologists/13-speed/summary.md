---
title: Tóm tắt
source: content/F6-programming-for-biologists/13-speed/summary.md
source_hash: "9e21043d"
translator: agent:f6-ch13
reviewed_by: ""
---

- Một chương trình đúng vẫn có thể quá chậm. Cho 1 000 từ đi dọc hệ gene của lambda mất 72 triệu phép so và nửa giây, còn cùng việc ấy với một triệu đoạn đọc và *E. coli* mất cả đêm (@sec:a-program-that-runs-all-night).
- Thuật toán là một phương pháp gồm những bước chính xác. Bậc tăng trưởng của nó nói số bước tăng theo dữ liệu ra sao: đi dọc tăng như $n$, và so mọi cặp tăng như $n^2$ (@sec:count-the-steps-of-a-program).
- Map đi thẳng tới đúng ngăn kéo. Tìm kiếm nhị phân chia đôi một danh sách đã xếp và cần 16 lần nhìn cho 48 478 từ. Cái giá là bộ nhớ, và thời gian để lập bảng (@sec:a-better-place-to-look).
- Hãy đo từng phần bằng đồng hồ trước khi sửa nó, và đo những việc nhỏ bằng benchmark. Phần mà bạn sửa đặt giới hạn cho cái lợi của cả chương trình (@sec:measure-before-you-change).
- Các goroutine chia việc cho nhiều lõi. Khi hai goroutine cùng ghi vào một ô, có những lần đếm bị mất mà không ai báo. Hãy cho mỗi goroutine một ô riêng, và gửi các tổng qua một kênh (@sec:many-hands-at-once).
- Trước hết phải đúng, rồi đo, rồi mới làm nhanh hơn nếu điều đó quan trọng. Hãy giữ chương trình chậm làm phép thử cho chương trình nhanh (@sec:fast-enough-to-stop).
- Từ một phage tới hệ gene lớn nhất, cách đi dọc tăng hơn ba triệu lần, còn tìm kiếm nhị phân tăng từ 16 lần nhìn lên 38 (@sec:program-speed-across-scales).

@fig:f6-13-summary đặt các cách để nhanh hơn cạnh nhau.

::: figure fig:f6-13-summary {fig=f6-13-summary width=1 alt="Bốn khung. (a) Một hàng dài các ô với một mũi tên ghé qua từng ô: đi dọc, n bước. (b) Một hàng thẻ được cắt đôi hết lần này đến lần khác: danh sách đã xếp, nhiều nhất 16 lần nhìn cho 48 478 từ. (c) Một chiếc tủ có một ngăn kéo mở: map, 1 câu hỏi. (d) Bốn người làm, mỗi người một ô, và các mũi tên tới một tổng: nhiều bàn tay, tốt nhất là nhân với số lõi."}
Cả chương trong một hình. Với mỗi khung, hãy nói bạn phải trả giá gì cho nó.
:::

Bây giờ, trước khi bắt đầu, bạn có thể nói một chương trình sẽ chạy bao lâu, tìm ra phần tốn thời gian, và chọn giữa một chỗ tìm tốt hơn, nhiều bàn tay hơn, và một giấc ngủ ngon.

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| thuật toán | @sec:count-the-steps-of-a-program |
| bậc tăng trưởng | @sec:count-the-steps-of-a-program |
| tìm kiếm nhị phân | @sec:a-better-place-to-look |
| chương trình song song | @sec:many-hands-at-once |
| tranh chấp dữ liệu | @sec:many-hands-at-once |

## Kí hiệu

| Kí hiệu | Nghĩa | Ở đâu |
| --- | --- | --- |
| $n$ | số giá trị của dữ liệu, ở đây là số đoạn đọc hoặc số chữ cái | @sec:count-the-steps-of-a-program |

## Nhớ lại

Gấp sách lại và trả lời trên giấy. Các câu hỏi trở về những chương trước, và hai câu cuối trở về Tập F4.

::: check chk:f6-13-recall
1. Vì sao một chương trình không được dựa vào thứ tự mà `range` đi dọc một map? (Chương 5.)
2. Thế nào là một đáp số đã biết tốt cho một bài kiểm thử? (Chương 6.)
3. Điểm Phred 20 nói gì về một chữ cái? (Chương 9.)
4. Vì sao tệp gốc được giữ nguyên, còn chương trình thì ghi ra một tệp mới? (Chương 7.)
5. Hạt giống của một chương trình ngẫu nhiên giúp gì cho người đọc chạy lại nó? (Chương 11.)
6. Bạn muốn sai số chuẩn của trung bình còn một nửa. Bạn cần số giá trị gấp mấy lần? (Tập F4.)
7. Vì sao một mẫu ngẫu nhiên tốt hơn một trăm thứ đầu tiên trong chồng? (Tập F4.)
:::
