---
title: Bậc tự do và giá trị p
source: content/F4-experiments-and-statistics/13-many-groups/04-degrees-of-freedom.md
source_hash: 3fad033b
translator: agent:f4-ch13
reviewed_by: ""
---

Một tỉ số bằng 23 là lớn, nhưng để biến bất kì F nào thành một giá trị p bạn cần biết F sẽ lắc bao nhiêu nếu các nhóm thật ra giống nhau. Cái lắc đó đặt bởi hai số đếm gọi là bậc tự do, một cho tử của tỉ số và một cho mẫu. Một bậc tự do là số giá trị tự do thay đổi một khi một trung bình đã được cố định: cố định một trung bình dùng hết một trong số đó, đó là vì sao mỗi số đếm hụt so với con số thô của các mục đúng bằng số trung bình được cố định.

Gọi $k$ là số nhóm và $n$ tổng số số đo qua tất cả các nhóm. Trung bình bình phương giữa nhóm tựa trên $k$ trung bình nhóm, tản quanh một trung bình chung, nên nó có $k - 1$ bậc tự do. Trung bình bình phương trong nhóm tựa trên $n$ số đo, tản quanh $k$ trung bình nhóm, nên nó có $n - k$ bậc tự do. Hai cái luôn cộng thành $n - 1$, bậc tự do của cả mẫu gộp.

::: example ex:f4-13-count-df (Bậc tự do của ví dụ xuyên suốt)
Ví dụ xuyên suốt có $k = 4$ nhóm và $n = 20$ cây tất cả. Trung bình bình phương giữa nhóm có $k - 1 = 3$ bậc tự do, đó là vì sao tổng bình phương giữa nhóm bằng 175 được chia cho 3. Trung bình bình phương trong nhóm có $n - k = 20 - 4 = 16$ bậc tự do, đó là vì sao tổng bình phương trong nhóm bằng 40 được chia cho 16. Hai số đếm cộng thành $3 + 16 = 19$, ít hơn hai mươi cây một, đúng như phải vậy.
:::

Với hai bậc tự do trong tay, F có một hình dạng đã biết khi các nhóm thật ra giống nhau. Hình dạng đó là phân bố F, và có một cái cho mỗi cặp bậc tự do. @fig:f4-13-f-distribution vẽ cái cho 3 và 16. Nó bắt đầu ở không, lên nhanh tới một bướu gần 0.3, và kéo lê thành một đuôi dài về bên phải. Đuôi dài đó kéo trung bình của nó lên gần một, khớp với cách đọc của phần trước: không có tác động của phân, hai độ trải cỡ bằng nhau và tỉ số của chúng cỡ một. Các giá trị xa ngoài đuôi phải là hiếm khi các nhóm giống nhau.

::: figure fig:f4-13-f-distribution {fig=f4-13-f-distribution width=0.9 alt="Một đường cong trên hai trục: thống kê F và tần suất của nó, cho 3 và 16 bậc tự do. Đường cong bắt đầu ở không, lên nhanh tới một bướu gần không phẩy ba, rồi kéo thành một đuôi dài về bên phải và xuống gần không ở khoảng năm. Một vạch đứng nằm ở ba phẩy hai bốn, giá trị cắt ra năm trong một trăm trên cùng, và diện tích đuôi nhỏ phía ngoài nó được tô. Một mũi tên chạy ra ngoài bên phải thang, cạnh một nhãn ghi F quan sát bằng hai mươi ba, xa ngoài đuôi, nơi diện tích phía ngoài là tí xíu."}
Phân bố F cho 3 và 16 bậc tự do, hình dạng của F khi các nhóm thật ra giống nhau. Phần đuôi được tô phía ngoài 3.24 chiếm năm trong một trăm diện tích. F quan sát bằng 23 nằm xa ngoài bên phải thang.
:::

Giá trị p là diện tích của đuôi phải đó vượt quá F của bạn. Nó là cơ hội, nếu các nhóm thật ra giống nhau, của một F lớn bằng cái bạn có được hoặc lớn hơn. Một F lớn ngồi xa ngoài đuôi, cắt ra một diện tích tí xíu, và vậy cho một giá trị p nhỏ. Bạn đọc diện tích từ một bảng của phân bố F hoặc từ phần mềm, nhập vào với hai bậc tự do.

::: example ex:f4-13-the-p-value (Từ F tới một giá trị p)
Với 3 và 16 bậc tự do, giá trị cắt ra năm phần trăm trên cùng của phân bố F là khoảng 3.24. Một F ở hoặc trên 3.24 sẽ được gọi là có ý nghĩa ở mức thường. Ví dụ xuyên suốt cho ra một F bằng 23, xa vượt 3.24 và xa ngoài đuôi, nên diện tích đuôi vượt quá nó là tí xíu, dưới hẳn một phần nghìn. Bốn loại phân khác nhau nhiều hơn biến thiên trong nhóm giải thích nổi, và kết quả là có ý nghĩa.
:::

::: check chk:f4-13-count-df
Một nghiên cứu so sánh sáu nhóm với tám số đo mỗi nhóm, nên $k = 6$ và $n = 48$. Hãy cho bậc tự do giữa nhóm và trong nhóm, và kiểm rằng chúng cộng thành $n - 1$.
:::

Thống kê F và hai bậc tự do của nó được báo cùng nhau, ở dạng $F$ với số đếm giữa nhóm và số đếm trong nhóm trong ngoặc, rồi giá trị p. Với ví dụ xuyên suốt bạn sẽ viết rằng các nhóm khác nhau, với F bằng 23 trên 3 và 16 bậc tự do và một giá trị p dưới một phần nghìn. Dòng đó nói các nhóm không phải đều giống nhau. Nó không nói loại phân nào thắng loại nào, và với tới điều đó là chủ đề của phần cuối.
