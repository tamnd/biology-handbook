---
title: Bài tập
source: content/F4-experiments-and-statistics/13-many-groups/exercises.md
source_hash: 09c8a30b
translator: agent:f4-ch13
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi bài, hãy hỏi: tôi đang chạy bao nhiêu phép thử, tôi đang so sánh hai độ trải nào, và câu trả lời sẽ trông thế nào nếu các nhóm thật ra giống nhau?

::: exercise exr:f4-13-count-pairs {level=1 kind=computation}
Dùng quy tắc rằng $k$ nhóm làm thành $k(k-1)/2$ cặp.

1. Ba nhóm làm thành bao nhiêu cặp?
2. Năm nhóm làm thành bao nhiêu cặp?
3. Tám nhóm làm thành bao nhiêu cặp?
:::

::: exercise exr:f4-13-count-df {level=1 kind=computation}
Một nghiên cứu có $k$ nhóm và $n$ số đo tất cả. Hãy cho bậc tự do giữa nhóm $k - 1$, bậc tự do trong nhóm $n - k$, và tổng của chúng.

1. Bốn nhóm, năm cái mỗi nhóm.
2. Ba nhóm, mười cái mỗi nhóm.
3. Sáu nhóm, bốn cái mỗi nhóm.
:::

::: exercise exr:f4-13-mean-square {level=1 kind=computation}
Một phân tích phương sai cho một tổng bình phương giữa nhóm bằng 120 trên 3 bậc tự do và một tổng bình phương trong nhóm bằng 80 trên 16 bậc tự do.

1. Tính trung bình bình phương giữa nhóm.
2. Tính trung bình bình phương trong nhóm.
3. Tính thống kê F như tỉ số của hai cái.
:::

::: exercise exr:f4-13-read-f-values {level=1 kind=context}
Ba nghiên cứu báo các thống kê F bằng 0.9, 4.0 và 30.0, mỗi cái trên cùng bậc tự do.

1. Giá trị nào gần nhất với cái bạn mong đợi khi các nhóm thật ra giống nhau, và vì sao?
2. Giá trị nào cho dấu hiệu mạnh nhất rằng các nhóm khác nhau?
3. Nói trong một câu vì sao một F dưới một không là bằng chứng của một khác biệt.
:::

::: exercise exr:f4-13-which-is-bigger {level=1 kind=data}
Một đồ thị dải cho thấy ba nhóm sáu cây mỗi nhóm. Ba trung bình nhóm ngồi ở 10, 11 và 10.5 xentimét. Trong mỗi nhóm các cây chạy qua khoảng 6 xentimét.

1. Gọi tên độ trải giữa nhóm và độ trải trong nhóm trong bức tranh này.
2. Nói trong hai cái cái nào lớn hơn.
3. Đoán thống kê F sẽ gần một hay trên hẳn một, và nói vì sao.
:::

::: exercise exr:f4-13-false-alarm-four {level=2 kind=computation}
Mỗi phép thử lặng, tức là không gọi khác biệt nào, với cơ hội $0.95$ khi các nhóm giống nhau, và các phép thử tách rời nhau.

1. Tính cơ hội cả sáu phép thử trên bốn nhóm giống nhau đều lặng, như $0.95^6$.
2. Tính cơ hội ít nhất một trong sáu kêu khác biệt.
3. Lặp lại cho ba phép thử giữa ba nhóm, và nói rủi ro thay đổi thế nào với ít nhóm hơn.
:::

::: exercise exr:f4-13-bonferroni-level {level=2 kind=computation}
Hiệu chỉnh Bonferroni chia mức của mỗi phép thử cho số so sánh, sao cho cả bộ giữ một rủi ro năm phần trăm.

1. Cho mức đã hiệu chỉnh cho 5 so sánh.
2. Cho mức đã hiệu chỉnh cho 10 so sánh.
3. Nói mức co lại làm gì với cơ hội bỏ lỡ một khác biệt thật.
:::

::: exercise exr:f4-13-full-anova {level=2 kind=data}
Ba nhóm bốn cây cho các chiều cao sau tính bằng xentimét. Nhóm 1: 4, 5, 6, 5. Nhóm 2: 7, 8, 9, 8. Nhóm 3: 10, 11, 12, 11.

1. Tìm ba trung bình nhóm và trung bình chung.
2. Tính tổng bình phương trong nhóm và tổng bình phương giữa nhóm.
3. Chia mỗi cái cho bậc tự do của nó và cho thống kê F.
:::

::: exercise exr:f4-13-interpret-report {level=2 kind=context}
Một bài báo viết: bốn chế độ ăn khác nhau về khối lượng tăng trung bình, F bằng 8.5 trên 3 và 36 bậc tự do, p dưới 0.001.

1. Dòng đó ngụ ý bao nhiêu nhóm và bao nhiêu con vật tất cả?
2. Nói bằng lời giản dị kết quả có bảo người đọc gì.
3. Nói kết quả không bảo người đọc gì, và các tác giả nên làm gì tiếp.
:::

::: exercise exr:f4-13-why-within-yardstick {level=2 kind=context}
Độ trải trong nhóm là thước đo mà độ trải giữa nhóm được cân so với.

1. Giải thích vì sao độ trải trong nhóm đại diện cho biến thiên bạn mong đợi khi không có tác động của phân.
2. Giải thích vì sao một loại phân có tác dụng nâng độ trải giữa nhóm nhưng để độ trải trong nhóm không đổi.
3. Nói điều gì sẽ xảy ra với thống kê F nếu độ trải trong nhóm lớn bên cạnh các khoảng cách giữa các trung bình.
:::

::: exercise exr:f4-13-estimate-year {level=2 kind=estimation}
Một phòng thí nghiệm chạy nhiều phép thử tách rời trong một năm, mỗi cái ở mức năm phần trăm thường, trên các so sánh nơi không có gì thật đang xảy ra.

1. Ước lượng cần bao nhiêu phép thử như vậy trước khi một báo động giả dễ xảy ra hơn là không, dùng $0.95$ nâng lên một luỹ thừa.
2. Ước lượng cơ hội ít nhất một báo động giả trong một năm 40 phép thử như vậy.
3. Nói trong một câu điều này nghĩa là gì cho một phòng thí nghiệm thử nhiều thứ và chỉ báo những cái ra có ý nghĩa.
:::

::: exercise exr:f4-13-plan-comparisons {level=3 kind=context}
Bạn phải thiết kế một thử nghiệm của một đối chứng và ba loại phân mới trên tăng trưởng cây con, và mục tiêu duy nhất của bạn là tìm ra loại phân nào thắng đối chứng.

1. Viết các so sánh bạn sẽ định trước thí nghiệm, và nói có bao nhiêu cái.
2. Nói vì sao bạn sẽ chạy một phân tích phương sai trước, trước bất kì so sánh nào trong số đó.
3. Nói bạn sẽ hiệu chỉnh các so sánh định trước theo số của chúng thế nào, và vì sao ít so sánh định trước hơn để lại nhiều lực hơn để thấy một tác động thật.
:::

::: exercise exr:f4-13-critique {level=3 kind=context}
Hãy tìm một báo cáo, một đoạn sách giáo khoa hay một bài báo so sánh ba nhóm trở lên bằng cách chạy một phép thử t trên mọi cặp.

1. Đếm số cặp được thử và tính cơ hội ít nhất một báo động giả nếu các nhóm giống nhau.
2. Nói các tác giả nên đã chạy phép thử duy nhất nào trước, và nó sẽ bảo họ gì.
3. Mô tả cách bạn sẽ viết lại phân tích: một phép thử toàn cục, rồi các so sánh định trước với một hiệu chỉnh.
:::

::: exercise exr:f4-13-df-add-up {level=3 kind=derivation}
Hãy chỉ ra rằng bậc tự do giữa nhóm và trong nhóm luôn cộng thành bậc tự do của cả mẫu gộp.

1. Viết số đếm giữa nhóm và số đếm trong nhóm theo số nhóm $k$ và tổng số số đo $n$.
2. Cộng hai số đếm và rút gọn.
3. Nói bằng lời vì sao tổng của một mẫu gộp $n$ số đo có $n - 1$ bậc tự do, và kiểm tổng của bạn so với nó.
:::

::: exercise exr:f4-13-own-data {level=3 kind=data}
Hãy gom một bộ số đo nhỏ của riêng bạn qua ba hoặc bốn nhóm: khối lượng các đồng xu của ba năm, chiều dài lá từ ba cây, hay thời gian nước chảy khỏi ba cái phễu, với ít nhất bốn cái mỗi nhóm.

1. Vẽ một đồ thị dải của tất cả các nhóm trên một thang và nói liệu độ trải giữa nhóm có trông lớn bên cạnh độ trải trong nhóm.
2. Tính các trung bình nhóm, trung bình chung, hai tổng bình phương, hai trung bình bình phương và thống kê F.
3. Đếm hai bậc tự do, và viết một hoặc hai câu về việc các nhóm có vẻ khác nhau nhiều hơn biến thiên trong nhóm giải thích nổi hay không.
:::
