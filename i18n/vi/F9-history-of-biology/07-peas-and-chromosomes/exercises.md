---
title: Bài tập
source: content/F9-history-of-biology/07-peas-and-chromosomes/exercises.md
source_hash: "7a9f531d"
translator: agent:f9-ch07
reviewed_by: ""
---

::: exercise exr:f9-07-first-in-print {level=1 kind=data}
Dùng @tbl:f9-07-dates.

1. Bài nào được in đầu tiên trong số những bài biết ngày in?
2. Từ khi nhận bài đến khi in bài tiếng Đức của de Vries là bao nhiêu ngày? Với bài đầu của Correns là bao nhiêu?
3. Một cuốn sách viết: "De Vries là người đầu tiên, vì bài của ông nêu tên quy luật, còn Correns đến sau." Từ "đầu tiên" ở đây trộn lẫn hai điều khác nhau nào?
:::

::: exercise exr:f9-07-one-plant {level=1 kind=computation}
Cây đầu tiên trong mười cây mà Mendel liệt kê cho hình dạng hạt có 45 hạt trơn và 12 hạt nhăn [@mendel1866].

1. Tìm số đếm kì vọng cho 3 trên 1.
2. Tính $\chi^2$.
3. So sánh nó với số trung bình của nó.
:::

::: exercise exr:f9-07-five-characters {level=1 kind=computation}
Hai dòng đậu bố mẹ khác nhau ở năm tính trạng. Con lai của chúng được để tự thụ phấn.

1. @prop:f9-07-mendels-series cho bao nhiêu cặp cùng khả năng, bao nhiêu loại con và bao nhiêu loại thuần chủng?
2. Bao nhiêu phần của số loại là thuần chủng? Bao nhiêu phần của số cây là thuần chủng?
3. Vì sao hai phần ấy không bằng nhau?
:::

::: exercise exr:f9-07-stevens-sentence {level=1 kind=context}
Hãy đọc lại câu của Stevens được trích trong @sec:stevens-and-the-small-chromosome.

1. Những sự kiện nào phải đúng để bà viết được câu ấy?
2. Câu ấy có nói rằng nhiễm sắc thể nhỏ là nguyên nhân không? Hãy tìm từ mà điều này phụ thuộc vào.
3. Nêu một điều mà câu ấy không cho thấy về các động vật khác.
:::

::: exercise exr:f9-07-who-found-it {level=1 kind=data}
Dùng @tbl:f9-07-finders.

1. Bản thân Morgan tìm ra bao nhiêu phần?
2. Báo cáo gọi Rawls, Hoge, Stark và Tice là cô hoặc bà. Cả bốn người này tìm ra bao nhiêu phần?
3. Vì sao không an toàn khi nói rằng mọi cái tên còn lại đều là của nam giới?
:::

::: exercise exr:f9-07-test-done-twice {level=2 kind=data}
Mendel thử 100 cây có quả xanh và thấy 60 cây cho đời con lẫn lộn, 40 cây giữ thuần. Ông làm lại phép thử và thấy 65 và 35 [@mendel1866]. Quy tắc nói 2 trên 1.

1. Tính $\chi^2$ cho từng phép thử.
2. Cộng số đếm của hai phép thử và tính lại $\chi^2$.
3. Người đọc sẽ nghĩ gì nếu Mendel chỉ in phép thử thứ hai?
4. Phép thử đầu có thật sự kém không? Hãy so sánh với số trung bình.
:::

::: exercise exr:f9-07-two-seeds-by-hand {level=2 kind=derivation}
Kiểm tra @prop:f9-07-mean-of-chi-square với $n = 2$ hạt và các xác suất $\frac34$ và $\frac14$.

1. Viết ba kết quả mà hai hạt có thể cho, cùng xác suất của chúng.
2. Tính $\chi^2$ cho từng kết quả.
3. Tìm số trung bình.
4. Phần nào của chứng minh sẽ hỏng nếu hạt thứ hai luôn có cùng dạng với hạt thứ nhất? Tìm số trung bình của $\chi^2$ trong trường hợp ấy.
:::

::: exercise exr:f9-07-look-nice {level=2 kind=computation}
Gọi một lần thử là "đẹp" khi $\chi^2$ của nó nhỏ đến mức chỉ 1 trong 4 lần thử trung thực cho một giá trị như vậy. Một người làm vườn lặp lại lần thử cho đến khi nó đẹp, và cô chỉ báo cáo lần đẹp ấy.

1. Xác suất để ít nhất một trong hai lần thử là đẹp bằng bao nhiêu? Trong ba lần?
2. Cô cần bao nhiêu lần thử để xác suất vượt 90 phần trăm?
3. Cô viết trong bài báo: "Mức phù hợp tốt đến nỗi ngẫu nhiên chỉ cho mức tốt hơn trong 1 trên 4 trường hợp." Cô phải nói thêm điều gì?
:::

::: exercise exr:f9-07-who-read-it {level=2 kind=estimation}
Hãy ước lượng từ năm 1866 đến năm 1899 có bao nhiêu người có thể đã đọc bài báo của Mendel đến hết.

1. Bắt đầu từ 115 nơi trao đổi ấn phẩm của hội. Đoán xem ở mỗi nơi có bao nhiêu người lật qua tập san, bao nhiêu phần trong số họ dừng ở một bài về con lai, và bao nhiêu phần trong số này đọc phần đại số.
2. Cộng thêm người đọc của bốn mươi bản in rời.
3. So sánh với các dấu vết in trong @fig:f9-07-mentions. Phỏng đoán nào của bạn yếu nhất?
:::

::: exercise exr:f9-07-wilsons-bugs {level=2 kind=computation}
Wilson cho các số này về tế bào cơ thể [@wilson1905]. Ở *Protenor*, con cái có 14 nhiễm sắc thể và con đực có 13. Ở *Lygaeus*, cả hai giới có 14, và con đực có một chiếc nhỏ trong một cặp.

1. Với mỗi loài bọ xít, tìm số nhiễm sắc thể trong trứng và trong hai loại tinh trùng.
2. Với mỗi loài, nói tinh trùng nào cho con cái.
3. McClung đã đoán rằng tinh trùng có nhiễm sắc thể phụ cho con đực. *Protenor* có đồng ý không?
4. Wilson nói rằng kiểu thứ nhất có thể bắt nguồn từ kiểu thứ hai. Điều gì phải xảy ra với nhiễm sắc thể nhỏ?
:::

::: exercise exr:f9-07-rank-the-sources {level=2 kind=context}
Bạn muốn biết Bateson có đọc bài báo của Mendel trên chuyến tàu ngày 8 tháng 5 năm 1900 không. Hãy xếp các nguồn này theo độ mạnh, và nêu một lí do cho mỗi vị trí. Nguồn thứ nhất, thứ ba và thứ tư là do chúng tôi đặt ra cho bài này.

1. Nhật kí của một hành khách với dòng "8 tháng 5. B. đọc một bài báo cũ về đậu suốt đường đến London."
2. Hồi kí của vợ ông, in năm 1928.
3. Một lá thư của Bateson ghi ngày 10 tháng 5 năm 1900, kể với một người bạn ông đã đọc gì, không nói ở đâu.
4. Một tờ báo năm 1950 kể câu chuyện về chuyến tàu.
:::

::: exercise exr:f9-07-better-of-two {level=3 kind=derivation}
Với một lần thử trung thực, giá trị p có thể rơi vào bất kì chỗ nào giữa 0 và 1 với khả năng như nhau. Pires và Branco giả sử rằng một lần thử có giá trị p dưới $\alpha$ được làm lại một lần nữa, và giá trị lớn hơn trong hai giá trị p được báo cáo [@pires2010].

1. Cho thấy rằng một giá trị p được báo cáo nằm dưới $x$ với xác suất $x^2$ khi $x$ nhỏ hơn $\alpha$.
2. Cho thấy rằng với $x$ lớn hơn $\alpha$, xác suất ấy là $x - \alpha + \alpha x$.
3. Lấy $\alpha = 0.2$. Trong 84 phép so sánh, bao nhiêu phép phải có giá trị p dưới 0,05 nếu mọi lần thử đều trung thực, và bao nhiêu theo quy tắc này?
4. Bạn sẽ tìm gì trong các giá trị p để phân biệt quy tắc này với một người làm vườn bịa ra những con số sát tỉ lệ?
:::

::: exercise exr:f9-07-one-formula {level=3 kind=derivation}
Cho thấy rằng với hai lớp có xác suất $p$ và $1-p$ ta có $\chi^2 = \frac{(O_1 - np)^2}{n p (1-p)}$.

1. Bắt đầu từ hai phần của tổng. Lớp thứ hai lệch bao nhiêu khi lớp thứ nhất lệch $d$?
2. Dùng công thức cho 5 474 hạt trơn trong 7 324 hạt.
3. Dùng nó để cho thấy trong một dòng rằng số trung bình của $\chi^2$ là 1.
:::

::: exercise exr:f9-07-an-honest-plan {level=3 kind=context}
Bạn của bạn định dùng hạt của một cây đậu lai để thử xem màu hoa có phân li 3 trên 1 không. Hãy viết một kế hoạch dài nhiều nhất mười dòng mà một người phê bình như Fisher không bắt bẻ được. Nói cô ấy gieo bao nhiêu hạt, ai đếm, cô ấy làm gì với những cây khó phân loại, khi nào cô ấy dừng, và cô ấy in gì. Sau đó nêu một điểm mà kế hoạch của bạn tốn hơn cách của Mendel.
:::

::: exercise exr:f9-07-credit-line {level=3 kind=context}
Hãy viết đoạn văn của một cuốn sách giáo khoa kể ai đã tìm ra nhiễm sắc thể và giới tính đi cùng nhau ra sao, nhiều nhất 90 từ. Đối chiếu từng nửa câu với @tbl:f9-07-two-reports và @sec:stevens-and-the-small-chromosome. Sau đó một bạn cùng lớp đánh dấu mỗi khẳng định là "có trong nguồn", "hợp lí nhưng không có trong nguồn" hoặc "sai".
:::
