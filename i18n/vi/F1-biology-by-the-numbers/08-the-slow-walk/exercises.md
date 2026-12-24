---
title: Bài tập
source: content/F1-biology-by-the-numbers/08-the-slow-walk/exercises.md
source_hash: 5f7dfd76
translator: agent:f1-ch08
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy cho mọi thời gian và khoảng cách kèm đơn vị của nó, và hỏi với mỗi đáp án: khoảng cách có đủ ngắn cho khuếch tán, như bề rộng của một tế bào, hay đủ dài để cần một cái bơm, như chiều dài của một dây thần kinh? Lấy một phân tử nhỏ trong nước là $D \approx \qty{1000}{\micro m^2/s}$ và một protein trong tế bào là $D \approx \qty{10}{\micro m^2/s}$ trừ khi bài toán nói khác.

::: exercise exr:f1-08-square-factors {level=1 kind=computation}
Một phân tử nhỏ đi qua một tế bào có bề rộng một đơn vị trong \qty{0.05}{s}.

1. Nó cần bao lâu để đi qua một tế bào rộng gấp đôi?
2. Rộng gấp ba?
3. Rộng gấp mười?
:::

::: exercise exr:f1-08-true-false {level=1 kind=context}
Với mỗi phát biểu, hãy nói nó đúng hay sai, và sửa những cái sai trong một dòng.

1. Với một cuộc đi ngẫu nhiên, khoảng cách gấp đôi mất thời gian gấp đôi.
2. Hệ số khuếch tán có đơn vị là một diện tích cho mỗi giây.
3. Một phân tử khuếch tán về phía nơi cần nó.
4. Qua một vi khuẩn, một phân tử nhỏ khuếch tán trong chưa đầy một phần nghìn của giây.
:::

::: exercise exr:f1-08-crossing-time {level=1 kind=computation}
Một phân tử nhỏ, với $D = \qty{1000}{\micro m^2/s}$, lang thang qua một khoảng cách \qty{10}{\micro m}.

1. Dùng $t = x^2/(2D)$ để tìm thời gian khuếch tán.
2. Cái này dài hay ngắn hơn thời gian đi qua một vi khuẩn \qty{1}{\micro m}, và theo hệ số bao nhiêu?
:::

::: exercise exr:f1-08-what-is-d {level=1 kind=context}
Hệ số khuếch tán $D$ của một phân tử phụ thuộc vào phân tử và vào môi trường quanh nó.

1. Nêu hai thứ về phân tử hay môi trường của nó làm $D$ lớn hơn.
2. Nêu hai thứ làm $D$ nhỏ hơn.
3. Tại sao đơn vị của $D$ phải là một diện tích cho mỗi giây, chứ không phải một tốc độ?
:::

::: exercise exr:f1-08-name-the-walk {level=1 kind=context}
Một đám phân tử bắt đầu ở một điểm và đi ngẫu nhiên.

1. Tại sao trung bình thường của vị trí của chúng vẫn ở điểm xuất phát, ngay cả sau một thời gian dài?
2. Tại sao độ dịch chuyển bình phương trung bình tăng lên, dù trung bình thường thì không?
3. Quan hệ đơn giản nào nối độ dịch chuyển bình phương trung bình với thời gian?
:::

::: exercise exr:f1-08-root-table {level=2 kind=computation}
Một phân tử nhỏ có $D = \qty{1000}{\micro m^2/s}$. Khoảng cách điển hình nó lang thang trong một thời gian $t$ là căn bậc hai của $2Dt$.

1. Tìm khoảng cách điển hình sau \qty{1}{ms}, sau \qty{1}{s}, và sau \qty{100}{s}.
2. Thời gian tăng theo hệ số một trăm nghìn từ đầu tới cuối. Khoảng cách tăng theo hệ số nào?
3. Trong một dòng, nói tại sao khoảng cách tăng chậm hơn nhiều so với thời gian.
:::

::: exercise exr:f1-08-protein-in-cell {level=2 kind=computation}
Một protein, với $D = \qty{10}{\micro m^2/s}$, đi qua một tế bào cơ thể rộng \qty{20}{\micro m}.

1. Tìm thời gian khuếch tán.
2. Một phân tử nhỏ, với $D = \qty{1000}{\micro m^2/s}$, đi qua cùng tế bào đó. Tìm thời gian của nó.
3. Protein chậm hơn theo hệ số nào, và tại sao?
:::

::: exercise exr:f1-08-oxygen-tissue {level=2 kind=estimation}
Oxy trong nước có $D \approx \qty{2000}{\micro m^2/s}$. Trong các mô của bạn các mạch máu nhỏ nằm cách nhau khoảng \qty{50}{\micro m}.

1. Ước lượng thời gian để oxy khuếch tán \qty{50}{\micro m}, từ một mạch máu tới các tế bào ở giữa.
2. Thế có đủ nhanh để giữ nguồn cung cho các tế bào từng khoảnh khắc không?
3. Nói tại sao các mạch máu phải gần nhau, và cái gì định ra chúng có thể cách nhau bao xa.
:::

::: exercise exr:f1-08-derive-rule {level=2 kind=derivation}
Chỉ ra, từng bước, thời gian khuếch tán suy ra từ định luật của cuộc đi như thế nào.

1. Bắt đầu từ $\langle x^2\rangle = 2Dt$ cho một cuộc đi dọc một chiều. Bằng lời, mỗi vế nghĩa là gì?
2. Một phân tử đã đi được một khoảng cách $x$. Đặt $x^2$ vào chỗ của độ dịch chuyển bình phương trung bình và giải ra thời gian $t$.
3. Từ kết quả của bạn, nếu khoảng cách được làm lớn gấp $k$ lần, thời gian tăng theo hệ số nào?
:::

::: exercise exr:f1-08-crossover {level=2 kind=estimation}
Một tế bào có thể di chuyển một protein hoặc bằng cách để nó khuếch tán, với $D = \qty{10}{\micro m^2/s}$, hoặc bằng cách chở nó trên một động cơ ở tốc độ đều \qty{1}{\micro m/s}. Thời gian khuếch tán của một khoảng cách $x$ là $x^2/(2D)$, và thời gian động cơ là $x/v$.

1. Đặt hai thời gian bằng nhau và giải ra khoảng cách $x$ nơi chúng khớp.
2. Dưới khoảng cách đó, cái nào nhanh hơn, và trên nó, cái nào?
3. Nói trong một dòng tại sao một tế bào dùng khuếch tán cho các bước nhảy ngắn và động cơ cho các bước dài.
:::

::: exercise exr:f1-08-knows-nothing {level=2 kind=context}
Một sách giáo khoa nói "oxy đi vào tế bào vì tế bào cần nó".

1. Câu này sai ở chỗ nào, xét theo cái một phân tử có thể và không thể cảm được?
2. Viết lại nó sao cho đúng, dùng ý về một cuộc đi ngẫu nhiên và về việc nhận phân tử vào.
3. Tại sao phiên bản đúng vẫn cho một dòng oxy ròng đi vào tế bào?
:::

::: exercise exr:f1-08-nerve {level=3 kind=estimation}
Một tế bào thần kinh chạy \qty{1}{m} từ cột sống tới bàn chân. Nó phải gửi các protein đi hết chiều dài.

1. Ước lượng thời gian để gửi một protein ($D = \qty{10}{\micro m^2/s}$) hết một mét bằng khuếch tán. Cho đáp án theo năm.
2. Một động cơ chở nó ở \qty{1}{\micro m/s} thay vào đó. Ước lượng thời gian đó, theo ngày.
3. Giải thích, xét theo cách mỗi thời gian tăng theo khoảng cách, tại sao động cơ thắng nhiều đến vậy qua một mét nhưng sẽ không đáng qua một micrômét.
:::

::: exercise exr:f1-08-max-cell {level=3 kind=estimation}
Một tế bào ăn và truyền tín hiệu bằng khuếch tán qua bề rộng của chính nó, và nó cần một phân tử nhỏ đi qua trong không quá khoảng \qty{1}{s} để theo kịp công việc của nó.

1. Với $D = \qty{1000}{\micro m^2/s}$, tìm bề rộng mà mất \qty{1}{s} để đi qua.
2. Các tế bào cơ thể bạn rộng khoảng \qty{20}{\micro m}. Điều đó so với đáp án của bạn thế nào, và sự so sánh nói cho bạn điều gì?
3. Những tế bào khổng lồ có tồn tại, như một dây thần kinh hay một trứng ếch. Nói, dùng chương này, một tế bào như thế phải làm gì mà một tế bào nhỏ thường không cần.
:::

::: exercise exr:f1-08-food-colour-lab {level=3 kind=data}
Thực hiện @lab:f1-08-food-colour và báo cáo công việc của bạn.

1. Cho độ sâu của nước, cỡ của giọt, và cả ba thời gian cho mỗi cái ly, không chỉ trung bình của chúng.
2. Nêu liệu ly ấm có lan nhanh hơn ly lạnh không, và theo hệ số khoảng bao nhiêu, như một dải trung thực từ giá trị thấp nhất tới cao nhất của bạn.
3. Nêu một dòng chảy bạn không thể dừng hẳn, và nói bạn phân biệt cái bò chậm của khuếch tán khỏi cái xoáy nhanh của một dòng chảy như thế nào.
:::
