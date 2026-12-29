---
title: "Kiểm thử: các ý sai"
source: content/F6-programming-for-biologists/06-tests/08-tests-wrong-ideas.md
source_hash: "b6aefcec"
translator: agent:f6-ch06
reviewed_by: ""
---

Hãy đọc từng ý, dừng lại, và nói xem nó sai ở đâu trước khi đọc tiếp.

::: misconception mis:f6-06-pass-means-right (Mọi bài kiểm thử đều đạt, vậy chương trình đúng)
PASS nói rằng chương trình cho đáp số mong muốn với những đầu vào của các bài kiểm thử. Hàm `gcShare` đã qua hết các bài của nó mà vẫn bỏ sót mọi chữ thường (@sec:what-tests-cannot-show). Hãy nói đã thử điều gì, và với những đầu vào nào.
:::

::: misconception mis:f6-06-tests-are-for-large-programs (Kiểm thử là để cho những chương trình lớn của dân chuyên nghiệp)
Những chương trình nhỏ cho ra các con số đi vào luận văn, bảng biểu và quyết định. Chương trình biến MsbA thành ảnh trong gương của nó là một công cụ nhỏ của một phòng thí nghiệm (@sec:tests-across-scales). Với một hàm mười dòng, một bài kiểm thử mười dòng là vừa vặn.
:::

::: misconception mis:f6-06-copy-the-output (Đáp số mong muốn có thể lấy từ chính chương trình)
Nghe thật tiện: chạy hàm, chép con số, dán vào bài kiểm thử. Về sau, một bài như thế có thể báo cho bạn rằng có gì đó đã thay đổi. Nó không thể cho bạn biết con số ấy đã từng đúng (@sec:a-known-answer-first). Đáp số mong muốn phải có nguồn gốc của riêng nó.
:::

::: misconception mis:f6-06-change-until-green (Bài kiểm thử hỏng nghĩa là: cứ đổi cho đến khi nó đạt)
Bạn cộng thêm 1, đổi chỗ hai dòng, hoặc sửa đáp số mong muốn. Thế là thông báo biến mất, còn nguyên nhân thì vẫn ở đó. Một bài kiểm thử hỏng là một quan sát. Hãy thu nhỏ trường hợp, nhìn vào khoảng giữa, và chỉ đổi một thứ mà bạn giải thích được (@sec:when-a-test-fails).
:::

::: misconception mis:f6-06-proof-replaces-test (Điều đã chứng minh thì không cần kiểm thử)
Chứng minh của @prop:f6-06-differences-distance nói về số chỗ khác nhau. Còn chương trình của bạn là một văn bản có nhiệm vụ tính ra con số ấy, và một vòng lặp bắt đầu trễ một chỗ thì không tính được (@sec:a-rule-for-every-input). Trong một số tập của bộ sách này có những khung nói rằng máy đã kiểm tra một chứng minh. Điều đó cũng là về toán học, không phải về một chương trình.
:::
