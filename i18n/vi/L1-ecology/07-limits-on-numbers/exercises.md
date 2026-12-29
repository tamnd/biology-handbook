---
title: Bài tập
source: content/L1-ecology/07-limits-on-numbers/exercises.md
source_hash: "b9f8c5dc"
translator: agent:l1-ch07
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:l1-07-which-depend {level=1 kind=context}
Mức sinh sản hoặc mức tử vong có phụ thuộc mật độ không? Hãy nói cả khi nào thì bạn không biết được.

1. Một đợt sương giá muộn giết 40 phần trăm số ong trong một đàn nhỏ và 40 phần trăm trong một đàn lớn.
2. Trên một vách đá có ít chim, đôi nào cũng có một gờ đá. Trên một vách đá đã đầy, cứ ba đôi thì một đôi không có chỗ và không sinh sản.
3. Trong một năm ẩm có nhiều ếch và mỗi con cái đẻ nhiều trứng. Trong một năm khô có ít ếch và mỗi con cái đẻ ít trứng.
4. Một loài giun ruột có ở 10 phần trăm số cừu non trong những năm ít cừu và ở 60 phần trăm trong những năm nhiều cừu.
:::

::: exercise exr:l1-07-frog-table {level=1 kind=computation}
Trong một ví dụ với những con số được đặt ra, mỗi con ếch của một cái ao mỗi năm có 0,8 con sống được đến lúc trưởng thành. Trong ao gần như trống, mức tử vong là 0,2 trên mỗi con ếch và mỗi năm, và mỗi con ếch cộng thêm 0,002.

1. Hãy lập bảng gồm số sinh trên mỗi con ếch, số chết trên mỗi con ếch và mức tăng của cả ao cho 50, 100, 150, 200 và 300 con ếch.
2. Khi có bao nhiêu ếch thì số sinh bằng số chết?
3. Với số nào trong bảng thì ao tăng nhiều nhất, và tăng bao nhiêu con ếch mỗi năm?
:::

::: exercise exr:l1-07-read-three-views {level=1 kind=data}
Hãy đọc các câu trả lời từ @fig:l1-07-logistic. Đừng tính.

1. Ở 60 con ốc, mỗi con mỗi năm có bao nhiêu lượt sinh và bao nhiêu lượt chết?
2. Ở 20 con ốc, ao tăng bao nhiêu con mỗi năm, và ở số ốc nào khác nó cũng tăng như vậy?
3. Khi nào số ốc vượt qua 50? Đường cong trong (c) có gì đặc biệt vào lúc ấy?
:::

::: exercise exr:l1-07-moth-by-hand {level=1 kind=computation}
Hãy lấy quy tắc có độ trễ một năm từ @sec:a-moth-every-nine-years: hệ số 2 khi con số của năm trước dưới 50, hệ số 1 khi từ 50 đến 100, và hệ số một nửa khi trên 100. Bắt đầu với 30, sau một năm cũng có 30.

1. Hãy viết các con số cho chín năm tiếp theo.
2. Từ đỉnh này đến đỉnh sau là bao nhiêu năm?
3. Cùng quy tắc ấy mà không có độ trễ thì cho gì?
:::

::: exercise exr:l1-07-lower-lalaja {level=2 kind=data}
Ở Lower Lalaja, ba phần ba của các tháng có những trung bình sau [@travis2023].

| Số cá trên 1 m² | Số con được đánh dấu trên mỗi cá cái và tháng | Tỉ lệ cá cái còn sống sau một tháng |
| --- | --- | --- |
| 1,14 | 0,447 | 0,891 |
| 2,00 | 0,281 | 0,873 |
| 2,89 | 0,185 | 0,892 |

1. Trong một tháng, một cá cái được thay bằng bao nhiêu cá cái? Hãy coi một nửa số con là cá cái.
2. Hãy nối điểm thứ hai và điểm thứ ba bằng một đường thẳng. Ở mật độ nào thì sự thay thế bằng đúng 1?
3. Hãy nêu hai lý do vì sao số cá không đứng yên ở đó.
:::

::: exercise exr:l1-07-seal-forecast {level=2 kind=computation}
Hãy dùng phép khớp của @sec:the-seals-come-back: 840 con hải cẩu năm 1978, $K = 5{,}300$ và $r = 0.18$ mỗi năm.

1. Mô hình cho bao nhiêu con trên bờ vào năm 1993 và vào năm 2009?
2. Đường cong không giới hạn bắt đầu từ 1 203 con năm 1978 và tăng với tốc độ 0,074 mỗi năm. Nó cho bao nhiêu vào hai năm ấy?
3. Năm 1993 có 4 524 con trên bờ [@huber2002]. Đường cong nào gần hơn, và một lần đếm này có đủ để chọn không?
4. Năm nào trong hai năm là phép thử tốt hơn, và vì sao?
:::

::: exercise exr:l1-07-sheep-forecast {level=2 kind=data}
Đường đi xuống trong @fig:l1-07-sheep nói rằng một năm sau, $N$ con cừu trở thành $N$ nhân với $e^{1.223 - 0.000691N}$.

1. Đường này cho bao nhiêu con vào tháng 8 sau một lần đếm được 1 300 con? Nó cho bao nhiêu sau 2 208 con?
2. Sau 2 208 con, lần đếm tiếp theo là 2 058 con. Đường này sai bao nhiêu con?
3. Tháng 8 năm 2023 có 1 854 con cừu [@soayreports2023]. Hãy cho dự báo cho tháng 8 năm 2024, và một khoảng mà bạn dám đánh cược.
4. Hãy nêu hai thứ bạn sẽ đo ngoài số cừu để dự báo tốt hơn.
:::

::: exercise exr:l1-07-snails-for-sale {level=2 kind=derivation}
Mỗi năm người ta bắt một số ốc cố định $H$ từ cái ao của @sec:a-first-model-of-a-limit, với $r = 1$ mỗi năm và $K = 100$. Khi đó mức tăng của ao là $N(1 - N/100) - H$.

1. Lấy $H = 30$. Hãy dùng @prop:l1-07-fastest-at-half để cho thấy số ốc giảm, dù nó là bao nhiêu.
2. Lấy $H = 20$. Hãy tìm hai số ốc mà tại đó mức tăng bằng 0.
3. Ao có 100 con ốc khi người ta bắt đầu lấy 20 con mỗi năm. Số ốc đi về đâu? Điều gì xảy ra nếu trước đó một mùa đông khắc nghiệt chỉ để lại 25 con?
4. Lượng khai thác lớn nhất có thể kéo dài mãi được gọi là [[maximum-sustainable-yield>|sản lượng khai thác bền vững tối đa]]. Ở đây nó lớn bao nhiêu? Vì sao bạn sẽ không khuyên ai lấy nhiều như thế?
:::

::: exercise exr:l1-07-both-lines {level=2 kind=derivation}
Trong một cái ao, số sinh trên mỗi cá thể là $b - \beta N$ và số chết trên mỗi cá thể là $d + \delta N$. Cả bốn số đều lớn hơn 0, và $b$ lớn hơn $d$.

1. Hãy cho thấy mức tăng trên mỗi cá thể là $r(1 - N/K)$ với $r = b - d$ và $K = (b - d)/(\beta + \delta)$.
2. Hãy tính $r$ và $K$ khi $b = 1.5$, $d = 0.5$, $\beta = 0.004$ và $\delta = 0.006$ mỗi năm.
3. Số đếm ốc đi sát theo đường cong logistic. Từ đó bạn có nói được số sinh giảm hay số chết tăng không?
:::

::: exercise exr:l1-07-moth-calendar {level=2 kind=estimation}
Esper và cộng sự tìm thấy 123 trận bùng phát của bướm chồi thông rụng lá giữa các năm 832 và 1981 [@esper2007].

1. Hãy ước lượng khoảng cách trung bình từ năm đầu và năm cuối, rồi so với 9,3 năm.
2. Sau năm 1981, những mùa hè nâu tiếp theo đến vào năm 2017 [@buntgen2020]. Khoảng bao nhiêu trận bùng phát bị thiếu?
3. Trong cả bộ số liệu, khoảng cách dài nhất là 20 năm. Một khoảng cách 36 năm có phải là lý do tốt để nghĩ rằng điều gì đó đã thay đổi không? Bạn còn hỏi gì về bộ số liệu ấy?
:::

::: exercise exr:l1-07-judge-deer {level=2 kind=context}
Một tờ báo viết về một ví dụ với những con số được đặt ra: "Đàn hươu rơi tự do! Trong 5 000 con hươu của vườn quốc gia chỉ còn 3 100 con sau mùa đông vừa rồi. Không cho ăn thì hai năm nữa chúng sẽ biến mất." Trong năm năm đầu của mười năm trước đó, các số đếm là 3 400, 4 600, 3 900, 4 800 và 3 300. Sau đó là 4 500, 4 900, 3 500, 4 400 và 5 000.

1. Số hươu đã thay đổi ra sao sau mỗi số đếm trong ba số đếm thấp nhất của danh sách?
2. Tờ báo bỏ quên nguyên nhân nào? Hãy viết một tít báo tốt hơn.
3. Bạn muốn thấy điều gì trước khi chấp nhận rằng lần này thì khác?
:::

::: exercise exr:l1-07-caddis-streams {level=3 kind=data}
Ấu trùng của loài bọ cánh lông *Zelandopsyche ingens* sống trong những con suối nhỏ ở New Zealand và ăn lá rụng. Ở ba con suối người ta thêm ấu trùng vào, ở ba con suối họ lấy ấu trùng ra, và ở ba con suối họ không thay đổi gì. Các con số là số ấu trùng trong 200 m suối trước khi thay đổi, sau khi thay đổi, và ở thế hệ tiếp theo [@mcintosh2022].

| Suối | Thay đổi | Trước | Sau | Thế hệ tiếp theo |
| --- | --- | --- | --- | --- |
| Affluent | thêm vào | 898 | 1 728 | 3 266 |
| Last | thêm vào | 240 | 432 | 139 |
| Sugarloaf | thêm vào | 191 | 573 | 185 |
| Moss | lấy ra | 651 | 459 | 239 |
| Poverty | lấy ra | 1 368 | 538 | 2 915 |
| Reservoir | lấy ra | 805 | 423 | 1 148 |
| Bill | không | 292 | 292 | 700 |
| Bob | không | 128 | 128 | 214 |
| Middle Bush | không | 758 | 758 | 6 348 |

1. Với mỗi con suối, hãy chia thế hệ tiếp theo cho con số sau khi thay đổi. So sánh ba nhóm.
2. Giả sử không có gì phụ thuộc mật độ. Bạn chờ đợi gì ở câu 1? Bạn thấy gì?
3. Bọ cánh lông trưởng thành biết bay, và chúng có thể đẻ trứng ở một con suối khác. Điều này có thể làm sự thay đổi biến mất như thế nào mà không cần chút phụ thuộc mật độ nào? Bạn sẽ thử điều đó ra sao?
4. Hãy nhìn ba con suối không có thay đổi. Chúng nói gì về quy mô của thí nghiệm?
:::

::: exercise exr:l1-07-cress-boxes {level=3 kind=context}
Hãy lập kế hoạch cho một thí nghiệm trên bệ cửa sổ cho biết cây cải mầm mọc chen chúc chết nhiều hơn, hay lớn ít hơn, hay cả hai. Bạn có mười hai cái hộp giống nhau, một bao đất, một gói hạt giống và một cái cân nhà bếp đọc được đến 0,1 g.

1. Hãy chọn các mật độ, số hộp cho mỗi mật độ, và chỗ đặt chúng trên bệ cửa.
2. Bạn đếm gì, và vào những ngày nào? Cuối cùng bạn cân gì?
3. Hãy vẽ đồ thị mà bạn chờ đợi nếu tổng khối lượng chững lại.
4. Một người bạn thấy ít cây sống trong các hộp đông và nói rằng hạt giống bị hỏng. Số đếm nào của bạn trả lời được điều này?
:::

::: exercise exr:l1-07-false-pull {level=3 kind=estimation}
Trong một khu rừng luôn luôn có đúng 1 000 con bọ cánh cứng. Một sinh viên không biết điều này và đếm chúng mỗi năm một lần trong 12 năm. Mỗi lần đếm sai do may rủi: hãy tung một đồng xu hai lần. Hai mặt sấp cho 1 200, hai mặt ngửa cho 800, và mỗi thứ một mặt cho 1 000.

1. Hãy tạo 12 số đếm bằng đồng xu. Sau một số đếm 1 200, số đếm tiếp theo giảm bao nhiêu lần? Sau 800, nó tăng bao nhiêu lần? Về lâu dài bạn chờ đợi những tỉ lệ nào?
2. Sinh viên kết luận rằng số bọ phụ thuộc mật độ rất mạnh. Sai ở đâu?
3. Điều này có nghĩa gì với 19 trên 21 năm của đàn cừu trong @sec:sheep-and-winters?
:::

::: exercise exr:l1-07-two-advisers {level=3 kind=context}
Một ngôi làng bị rầy nâu trong ruộng lúa đã hai năm liền. Cố vấn A nói: "Rầy trở lại vì nhện đã chết. Đừng phun trong những tuần đầu." Cố vấn B nói: "Chất độc làm rầy đẻ nhiều trứng hơn. Hãy đổi sang loại khác."

1. Những phát hiện nào trong @sec:a-rice-field-without-spiders ủng hộ A, và những phát hiện nào ủng hộ B?
2. Với mỗi cố vấn, hãy nêu một điểm yếu trong bằng chứng ấy.
3. Ngôi làng có thể dành ra tám thửa ruộng trong một năm. Hãy viết một kế hoạch dài nhất sáu câu giúp họ lựa chọn.
:::
