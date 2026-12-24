---
title: Bài tập
source: content/F1-biology-by-the-numbers/05-counting-molecules/exercises.md
source_hash: 45497ee9
translator: agent:f1-ch05
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi số đếm, hãy mang theo thể tích và nồng độ của nó, và nói số đếm đúng trong tế bào nào. Cho mỗi giá trị kèm đơn vị của nó, và giữ đáp số đến một hệ số hai.

::: exercise exr:f1-05-cross-bridge {level=1 kind=computation}
Băng qua cây cầu đếm phân tử của @sec:the-counting-bridge.

1. Một nhúm muối là khoảng \qty{0.1}{g}. Muối ăn có khối lượng mol khoảng \qty{58.5}{g/mol}. Đó là bao nhiêu đơn vị công thức?
2. Một mẫu giữ \qty{3e20}{} phân tử glucose, khối lượng mol khoảng \qty{180}{g/mol}. Đó là khối lượng bao nhiêu, tính bằng gam?
:::

::: exercise exr:f1-05-nanomolar-counts {level=2 kind=computation}
Dùng quy tắc nanômôlan: trong một *E. coli* \qty{1}{fL}, một nanômôlan là khoảng một phân tử. Cho số đếm xấp xỉ cho mỗi nồng độ trong một tế bào như thế.

1. Một protein ở \qty{10}{nM}.
2. Một protein ở \qty{1}{\micro M}.
3. Một phân tử nhỏ ở \qty{1}{mM}.
:::

::: exercise exr:f1-05-recall-volumes {level=1 kind=context}
Theo trí nhớ, cho thể tích của một *E. coli*, một tế bào nấm men nảy chồi, và một tế bào người, mỗi giá trị kèm đơn vị của nó và đến một hệ số hai. Rồi nói vì sao \qty{1}{\micro m^3} và \qty{1}{fL} là cùng một thể tích.
:::

::: exercise exr:f1-05-human-cell {level=2 kind=computation}
Một tế bào người là khoảng \qty{2000}{fL}, không phải \qty{1}{fL}. Dùng $N = c \, V \, N_\mathrm{A}$ (@eq:f1-05-count).

1. Khoảng bao nhiêu bản của một protein ở \qty{1}{nM} trong một tế bào người?
2. Khoảng bao nhiêu bản ở \qty{1}{\micro M}?
3. Trong một câu, nói vì sao cùng một nồng độ cho nhiều bản hơn hẳn trong một tế bào người so với trong một vi khuẩn.
:::

::: exercise exr:f1-05-count-to-conc {level=2 kind=computation}
Biến một số đếm trở lại thành một nồng độ trong một *E. coli* \qty{1}{fL}, dùng @eq:f1-05-conc.

1. Một protein có mặt ở 10 bản. Đó là nồng độ bao nhiêu, tính bằng nanômôlan?
2. Một gene nằm trên một bản của nhiễm sắc thể, nên một bản mỗi tế bào. Đó là nồng độ bao nhiêu?
3. Vì sao không có nồng độ nào trong tế bào ấy nằm giữa không và khoảng một nanômôlan?
:::

::: exercise exr:f1-05-chance {level=2 kind=estimation}
Một protein được tạo ra và bị phá vỡ một cách ngẫu nhiên, nên số đếm mỗi tế bào của nó theo mẫu của @rem:f1-05-poisson: phần tế bào không có bản nào là khoảng $e^{-\bar{N}}$, và độ tản tương đối là khoảng $1/\sqrt{\bar{N}}$.

1. Ở mức trung bình \qty{0.5}{} bản mỗi tế bào, khoảng bao nhiêu phần tế bào không giữ bản nào?
2. Ở mức trung bình \qty{2}{} bản, khoảng bao nhiêu phần không giữ bản nào?
3. Ở mức trung bình \qty{100}{} bản và ở \qty{1e4}{} bản, cho độ tản tương đối. Số đếm nào trông ổn định từ tế bào này sang tế bào khác?
:::

::: exercise exr:f1-05-water {level=2 kind=estimation}
Nước trong một tế bào nằm ở khoảng \qty{40}{M}.

1. Ước lượng số phân tử nước trong một tế bào người khoảng \qty{2000}{fL}.
2. Cho đáp số dưới dạng một lũy thừa của mười, và nói vì sao nó chỉ tốt đến khoảng một hệ số hai.
:::

::: exercise exr:f1-05-dilution-report {level=3 kind=data}
Thực hiện @lab:f1-05-dilution và báo cáo phần việc của bạn.

1. Cho cốc mà tại đó bạn không còn thấy màu nữa, và ghi lại cốc đối chứng nước trong.
2. Lấy một phẩm màu thực phẩm đậm là khoảng \qty{1}{mM} và một giọt là \qty{0.05}{mL}, ước lượng số đếm phân tử phẩm màu trong một giọt của cốc đầu tiên bạn gọi là trong.
3. Trong một câu, nói hoạt động này cho thấy điều gì về việc đọc một số đếm từ những gì mắt có thể thấy.
:::

::: exercise exr:f1-05-fermi-body {level=3 kind=estimation}
Ước lượng tổng số bản của một yếu tố phiên mã trong toàn bộ tế bào của cơ thể bạn, nếu nó nằm ở khoảng \qty{1}{nM} trong mỗi tế bào. Bạn sẽ cần số bản trong một tế bào người và số tế bào trong một cơ thể, khoảng \qty{3e13}{} từ Chương 4. Nơi một thừa số không chắc, hãy đoán nó với một giới hạn thấp và một giới hạn cao rồi lấy [[geometric-mean|trung bình nhân]] của chúng. Trình bày phần tính của bạn như một chuỗi lũy thừa của mười, và cho đáp số dưới dạng một bậc độ lớn. Đây là một [[fermi-estimate|ước lượng Fermi]] thuộc loại bạn đã gặp ở Chương 3.
:::
