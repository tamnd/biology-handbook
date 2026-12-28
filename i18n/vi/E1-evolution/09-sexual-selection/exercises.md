---
title: Bài tập
source: content/E1-evolution/09-sexual-selection/exercises.md
source_hash: "8f9d2593"
translator: agent:e1-ch09
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi câu trả lời, hãy nói cái gì đã được đếm, và so với ai. Những con số không có nguồn là do bịa ra cho bài tập.

::: exercise exr:e1-09-before-and-after {level=1 kind=data}
Bảng cho số tổ trung bình của mỗi con đực trong thí nghiệm của Andersson [@andersson1982].

| Nhóm | Trước | Tổ mới sau đó |
| --- | --- | --- |
| cắt ngắn | 1,33 | 0,44 |
| cắt rồi dán lại | 1,56 | 0,89 |
| không cắt | 1,44 | 0,44 |
| nối dài | 1,67 | 1,89 |

Hãy tìm mức thay đổi của mỗi nhóm. Nhóm nào thay đổi nhiều nhất, và theo chiều nào? Nói rằng việc nối dài đuôi đã "nâng" số tổ lên có đúng không?
:::

::: exercise exr:e1-09-frog-pond {level=1 kind=computation}
Trong một cái ao có 60 con ếch đực và 60 con ếch cái. Đêm nào con đực nào cũng kêu. Một con cái sẵn sàng đẻ vào một đêm trong 20 đêm. Trung bình mỗi đêm có bao nhiêu con cái sẵn sàng? Hãy tìm tỉ lệ giới tính hữu dụng. Nó thay đổi thế nào nếu mỗi đêm một phần ba số con đực vắng mặt để đi ăn?
:::

::: exercise exr:e1-09-painted-throats {level=1 kind=context}
Một sinh viên sơn đỏ cổ họng của 20 con thằn lằn đực và không làm gì với 20 con khác. Sau hai tuần, những con đực được sơn có nhiều con cái hơn trên đất của chúng. Cô viết: "Con cái thích màu đỏ." Hãy nêu một nhóm đối chứng còn thiếu, và một cách giải thích khác mà nhóm đó sẽ kiểm tra.
:::

::: exercise exr:e1-09-same-mean {level=1 kind=computation}
Trong một đàn, 50 con đực và 50 con cái có 300 con non. Mười con đực là bố của 240 con trong số đó. Hãy tìm số con trung bình của một con cái, của một con đực, của một con trong nhóm mười con, và của một con trong bốn mươi con đực còn lại.
:::

::: exercise exr:e1-09-bateman-means {level=2 kind=data}
Đây là những con ruồi của @fig:e1-09-bateman-lines (a), theo bảng số in năm 2000 [@jones2000]. Mỗi ô có số con trung bình và, trong ngoặc, số con ruồi.

| Số bạn tình | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Con đực | 0 (5) | 45,2 (30) | 77,0 (23) | 125,0 (14) |
| Con cái | 0 (1) | 71,4 (28) | 65,1 (39) | 77,8 (4) |

1. Hãy tìm số con trung bình của tất cả 72 con đực, và của tất cả 72 con cái.
2. Vì sao hai con số phải gần nhau?
3. Điểm cuối cùng của con cái dựa trên bao nhiêu con cái? Điều này có nghĩa gì với đường gần nằm ngang?
:::

::: exercise exr:e1-09-best-song {level=2 kind=computation}
Một con dế đực có thể gáy số giờ khác nhau mỗi đêm. Bảng cho xác suất nó sống qua mùa và số bạn tình nó có được nếu sống.

| Số giờ gáy | 0 | 2 | 4 | 6 |
| --- | --- | --- | --- | --- |
| Xác suất sống, khi có ruồi | 0,90 | 0,70 | 0,50 | 0,20 |
| Xác suất sống, khi không có ruồi | 0,95 | 0,90 | 0,85 | 0,80 |
| Số bạn tình nếu sống | 1 | 2 | 3 | 4 |

1. Hãy tìm số bạn tình trung bình cho mỗi độ dài tiếng gáy, khi có ruồi và khi không có ruồi.
2. Độ dài nào lan rộng trong mỗi trường hợp?
3. Vì sao độ dài tốt nhất khi có ruồi lại không có xác suất sống cao nhất?
:::

::: exercise exr:e1-09-turning-point {level=2 kind=derivation}
Hãy xem lại con đực yếu của @ex:e1-09-no-bluff. Với đuôi ngắn nó sống với xác suất 0,6 và có 2 bạn tình. Đuôi dài cho 4 bạn tình và làm xác suất sống giảm một lượng $x$.

1. Hãy viết số bạn tình trung bình khi có đuôi dài thành một công thức theo $x$.
2. Với $x$ nào thì hai cái đuôi tốt ngang nhau?
3. Hãy làm như vậy cho con đực khoẻ, có xác suất sống 0,8 khi đuôi ngắn.
4. Giả sử đuôi dài lấy đi 0,35 của cả hai. Cái đuôi nào tốt nhất cho mỗi con? Phần mất là cùng một con số, vậy khác biệt về giá nằm ở đâu?
:::

::: exercise exr:e1-09-many-males {level=2 kind=data}
Trong các thùng cá chìa vôi có sáu con đực và hai con cái, các đường là "27,7 cộng 14,5 con non cho mỗi bạn tình" với con cái và "2,2 cộng 20,5 cho mỗi bạn tình" với con đực. Khác biệt của hai độ dốc không lớn hơn mức mà sự ngẫu nhiên dễ tạo ra [@jones2000].

1. Mỗi đường dự đoán bao nhiêu con non khi có một, hai và ba bạn tình?
2. Theo các đường này, giới nào được lợi nhiều hơn từ một bạn tình thêm vào?
3. Một tờ báo viết: "Khi con đực nhiều, vai trò của cá chìa vôi đảo ngược." Bạn được nói gì, và không được nói gì?
:::

::: exercise exr:e1-09-better-land {level=2 kind=context}
Con cái của một loài chim hót làm tổ với những con đực giữ đất có nhiều côn trùng. Cách giải thích 1: con cái chọn đất. Cách giải thích 2: con cái chọn con đực khoẻ, và con đực khoẻ giành được đất. Hãy thiết kế một thí nghiệm ngoài tự nhiên có thể phân biệt hai cách. Hãy nêu cách xử lí, đối chứng, và kết quả mà mỗi cách giải thích chờ đợi.
:::

::: exercise exr:e1-09-spots-per-month {level=2 kind=estimation}
Trong các ao của Endler có cá săn mồi nguy hiểm, số đốm trung bình giảm từ khoảng 11,8 ở tháng 6 xuống khoảng 9,4 ở tháng 20 [@endler1980].

1. Hãy ước lượng phần mất mỗi tháng.
2. Nếu phần mất tiếp tục với cùng tốc độ, thì sau bao nhiêu tháng nữa con đực sẽ có 5 đốm?
3. Hãy nêu hai lí do vì sao thời gian thật có lẽ dài hơn, hoặc vì sao chúng có thể không bao giờ xuống đến 5.
:::

::: exercise exr:e1-09-exact-chance {level=3 kind=computation}
Trong @lab:e1-09-turn-the-coins, chín hiệu số không có dấu là 2, 2, 3, 1, 0, 3, 0, 0 và 1.

1. Ba số trong đó là 0. Vì sao bạn có thể bỏ chúng đi? Có bao nhiêu cách đặt dấu cho các số còn lại?
2. Những cách nào cho tổng từ 10 trở lên? Hãy đếm chúng.
3. Hãy tìm xác suất chính xác, và so với kết quả từ đồng xu của bạn.
4. Bài báo kiểm tra cả hai chiều. Xác suất để một tổng cách 0 ít nhất là 10, lên hoặc xuống, là bao nhiêu? Lập luận cho cái đuôi có còn mạnh như trước không?
:::

::: exercise exr:e1-09-silent-wings {level=3 kind=estimation}
Trên đảo Kauai, tỉ lệ dế đực im lặng tăng lên khoảng 90 phần trăm trong chưa đến 20 thế hệ [@zuk2006]. Giả sử nó bắt đầu ở 1 phần trăm, và chỉ đếm con đực, như thể chúng là hai dòng.

1. Hãy tìm tỉ số giữa con đực im lặng và con đực biết gáy lúc đầu và lúc cuối.
2. Tỉ số phải nhân với thừa số nào trong mỗi thế hệ của 20 thế hệ? Hãy dùng quy tắc của Chương 5, rằng tỉ số được nhân với cùng một thừa số mỗi lần.
3. Hãy nói bằng lời thừa số này nghĩa là gì. Nó lớn hay nhỏ so với 10 phần trăm mà một ví dụ trong sách giáo khoa thường dùng?
4. Hãy nêu một điều có thể làm cho thừa số thật khác đi.
:::

::: exercise exr:e1-09-few-choosy {level=3 kind=derivation}
Hãy làm lại @ex:e1-09-a-link-appears cho một quần thể trong đó một phần năm số con vật mang sở thích. Allele đuôi dài vẫn ở một nửa, và hai điều độc lập.

1. Hãy tìm tỉ lệ của allele đuôi dài, của sở thích, và của cả hai cùng lúc trong tất cả các con non.
2. Hãy so sánh tỉ lệ của sở thích ở những con non có và không có allele đuôi dài.
3. Cho sở thích bắt đầu với một tỉ lệ $c$ bất kì. Hãy chỉ ra rằng ở thế hệ đầu tiên tỉ lệ của nó vẫn là $c$. Vì sao nó không ở đó mãi mãi?
:::

::: exercise exr:e1-09-see-or-prefer {level=3 kind=context}
Thí nghiệm năm 1982 không thể nói con cái thích đuôi dài hay chỉ nhìn thấy nó từ xa hơn. Hãy lập kế hoạch cho một thí nghiệm có thể nói điều đó, trên chim goá phụ hoặc trên một loài chim khác có vật trang trí. Hãy nói chim nhìn thấy gì và từ đâu, việc bốc thăm được dùng thế nào, đối chứng của bạn là gì, và bạn đếm cái gì. Hãy nêu kết quả mà mỗi cách giải thích trong hai cách chờ đợi, và một kết quả khiến bạn không giữ được cách nào.
:::

::: exercise exr:e1-09-three-trains {level=3 kind=context}
Ba nghiên cứu về công cho ba kết quả: nhiều đốm mắt hơn thì nhiều lần giao phối hơn [@petrie1991]; không có liên hệ nào trong bảy năm [@takahashi2008]; và chỉ giảm số lần giao phối sau khi cắt từ 20 đốm mắt trở lên [@dakin2011]. Hãy viết một nhận xét dài nhiều nhất mười câu. Hãy nói mỗi nghiên cứu kiểm tra những nhận định nào, cả ba có thể cùng đúng không, và bạn sẽ làm nghiên cứu nào tiếp theo. Hãy tránh các từ "đã chứng minh" và "đã bác bỏ".
:::
