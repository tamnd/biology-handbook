---
title: Bài tập
source: content/E1-evolution/06-how-selection-moves-a-trait/exercises.md
source_hash: 3e718383
translator: agent:e1-ch06
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy lập một bảng các bản sao trước khi dùng công thức, và với mỗi đáp số hãy viết thêm một câu về các con vật hay cây đó. Những con số không có nguồn là do bịa ra cho bài tập.

::: exercise exr:e1-06-snails-by-hand {level=1 kind=computation}
Trong 1000 con ốc sên mới nở, 250 con là $AA$, 500 con là $Aa$ và 250 con là $aa$. Trong mỗi trăm con, chim hoét để lại 80, 60 và 40 con còn sống. Hãy lập bảng của một thế hệ. Tỉ lệ của $A$ trong các con sống sót là bao nhiêu, và nó đã thay đổi bao nhiêu?
:::

::: exercise exr:e1-06-kinder-year {level=1 kind=context}
Năm sau có ít chim hoét, và ba mức sống sót của ốc sên là 0,96, 0,72 và 0,48. Trước khi tính, hãy đoán xem tỉ lệ của $A$ thay đổi nhiều hơn, ít hơn hay bằng so với khi có 0,80, 0,60 và 0,40. Hãy nêu lí do.
:::

::: exercise exr:e1-06-read-the-shape {level=1 kind=data}
Bảng cho biết phần cá trong mỗi lớp chiều dài đã sống qua một mùa hè. Hãy gọi tên dạng chọn lọc ở mỗi hồ.

| Chiều dài | 4 cm | 6 cm | 8 cm | 10 cm | 12 cm |
| --- | --- | --- | --- | --- | --- |
| Hồ 1 | 0,20 | 0,35 | 0,50 | 0,55 | 0,70 |
| Hồ 2 | 0,60 | 0,35 | 0,20 | 0,40 | 0,65 |
| Hồ 3 | 0,25 | 0,50 | 0,60 | 0,45 | 0,20 |
:::

::: exercise exr:e1-06-early-and-late {level=2 kind=computation}
Một allele $A$ trội và có lợi: $w_{11} = w_{12} = 1$ và $w_{22} = 0.5$.

1. Tìm $\Delta p$ khi $p = 0.2$.
2. Tìm $\Delta p$ khi $p = 0.8$.
3. Thừa số $pq$ như nhau trong cả hai trường hợp. Vì sao hai thay đổi lại khác nhau nhiều như vậy?
:::

::: exercise exr:e1-06-find-balance {level=2 kind=computation}
Giá trị thích nghi tương đối của ba kiểu gene là $w_{11} = 0.8$, $w_{12} = 1$ và $w_{22} = 0.4$.

1. Tìm điểm cân bằng $p_\mathrm{e}$.
2. Hãy chỉ ra rằng $\Delta p = 0$ tại đó.
3. Tìm tỉ lệ của ba kiểu gene ở các cá thể mới sinh, và giá trị thích nghi trung bình. Quần thể có thể đạt giá trị thích nghi trung bình bằng 1 không?
:::

::: exercise exr:e1-06-three-harvests {level=2 kind=data}
Một nhà chọn giống chọn cà chua theo độ ngọt qua ba thế hệ, và ghi lại chênh lệch chọn lọc cùng đáp ứng, theo cùng một đơn vị.

| Thế hệ | $S$ | $R$ |
| --- | --- | --- |
| 1 | 4,0 | 1,3 |
| 2 | 3,8 | 1,0 |
| 3 | 4,2 | 1,3 |

Hãy ước lượng hệ số di truyền từ cả ba thế hệ gộp lại. Vì sao cách này tốt hơn là chỉ dùng thế hệ đầu? Bạn sẽ nghi ngờ điều gì nếu thế hệ thứ tư cho $S = 4.0$ và $R = 0.1$?
:::

::: exercise exr:e1-06-birth-classes {level=2 kind=data}
Bốn lớp cân nặng từ bệnh viện ở London [@karn1951; @coop2020]:

| Cân nặng lúc sinh | 1,4 kg | 2,3 kg | 3,4 kg | 4,5 kg |
| --- | --- | --- | --- | --- |
| Số trẻ | 69 | 372 | 2103 | 96 |
| Số trẻ mất | 47 | 27 | 42 | 7 |

1. Tìm số trẻ mất trong mỗi trăm trẻ ở từng lớp.
2. Hãy cho lớp tốt nhất trong bốn lớp giá trị thích nghi 1, và tìm giá trị thích nghi tương đối của các lớp khác.
3. Thêm hoặc bớt một ca tử vong ở lớp nặng nhất sẽ làm giá trị của lớp đó thay đổi bao nhiêu? Điều này nói gì về đầu bên phải của đường cong?
:::

::: exercise exr:e1-06-price-table {level=2 kind=computation}
Ba con chim có số vệt trên cánh là $z = 1$, $3$ và $5$. Chúng để lại $w = 1$, $2$ và $3$ con, với các giá trị trung bình là 1, 3 và 4. Tìm hai phần của phương trình Price và tổng của chúng. Hãy kiểm tra tổng đó bằng cách tìm trực tiếp trung bình của sáu con.
:::

::: exercise exr:e1-06-chicks-and-food {level=2 kind=context}
Chim nhạn có cánh dài thì có con cánh dài. Một người nói "do allele", và một người khác nói "do chỗ kiếm ăn tốt". Hãy thiết kế một nghiên cứu trên các tổ ngoài tự nhiên có thể phân xử giữa hai người. Hãy nêu phép so sánh, đối chứng, và kết quả mà mỗi người chờ đợi.
:::

::: exercise exr:e1-06-milk {level=2 kind=estimation}
Trong một đàn bò, mỗi con cho khoảng 6000 kg sữa một năm. Việc lấy con từ những con cái tốt nhất và từ những con đực đã sinh ra bò tốt cho một chênh lệch chọn lọc khoảng 500 kg. Hệ số di truyền gần 0,3, và một thế hệ bò mất khoảng 5 năm. Hãy ước lượng cần bao nhiêu năm để tăng thêm 1500 kg. Hãy nêu một lí do khiến thời gian thật có thể dài hơn.
:::

::: exercise exr:e1-06-lethal-rule {level=3 kind=derivation}
Hãy suy ra @eq:e1-06-lethal-share từ @prop:e1-06-allele-change.

1. Đặt $w_{11} = w_{12} = 1$ và $w_{22} = 0$ vào công thức, và chỉ ra rằng tỉ lệ mới của $a$ là $q/(1 + q)$.
2. Hãy chỉ ra rằng một chia cho tỉ lệ tăng thêm 1 sau mỗi thế hệ.
3. Dùng bước 2 để viết tỉ lệ sau $t$ thế hệ.
:::

::: exercise exr:e1-06-worst-in-the-middle {level=3 kind=derivation}
Bây giờ hãy cho thể dị hợp sống *kém nhất*: $w_{11} = w_{22} = 1$ và $w_{12} = 0.8$.

1. Hãy chỉ ra rằng dấu ngoặc của công thức là $0.2\,(p - q)$.
2. Điều gì xảy ra với một quần thể bắt đầu ở $p = 0.45$, và với một quần thể bắt đầu ở $p = 0.55$?
3. Có một điểm cân bằng ở một nửa. Nó khác điểm cân bằng của ruồi ở chỗ nào?
:::

::: exercise exr:e1-06-harder-choice {level=3 kind=computation sim=breeder}
Hãy dùng mô phỏng `breeder`, hoặc bảng trong thư mục `out` của nó.

1. Hãy tiên đoán đáp ứng với hệ số di truyền 0,5 khi nhà chọn giống giữ lại một nửa, một phần năm và một phần hai mươi số con vật. Chênh lệch chọn lọc của một tính trạng hình chuông là khoảng 0,80, 1,40 và 2,06 độ lệch chuẩn.
2. Hãy chạy chương trình với `-keep 0.5` và `-keep 0.05` rồi so sánh.
3. Một nhà chọn giống có 500 con vật giữ lại 5 con tốt nhất mỗi năm. Đáp ứng đầu tiên thì lớn. Hãy nêu hai lí do vì sao đây có thể là một kế hoạch kém cho 20 thế hệ.
:::

::: exercise exr:e1-06-two-lines {level=3 kind=context}
Hãy lập kế hoạch một thí nghiệm chọn lọc một cây lớn nhanh, chẳng hạn một cây họ cải, theo chiều cao lúc ra hoa qua năm thế hệ. Hãy nói bạn giữ bao nhiêu dòng, những cây nào làm bố mẹ trong mỗi dòng, đối chứng của bạn là gì, và bạn giữ những gì không đổi. Rồi hãy nói bạn kết luận gì nếu (a) dòng cao tăng lên và đối chứng đứng yên, (b) cả hai tăng cùng một lượng, (c) không dòng nào dịch chuyển.
:::

::: exercise exr:e1-06-stags {level=3 kind=context}
Trên đảo Rum, kích thước gạc có di truyền, và hươu đực gạc lớn để lại nhiều con hơn, nhưng gạc không lớn lên trong gần 30 năm [@kruuk2002]. Một người bạn kết luận: "Vậy phương trình nhà chọn giống là sai." Hãy đánh giá lời khẳng định đó. Hãy nói điều kiện nào của @prop:e1-06-breeders-equation có thể đã không đúng, và đề nghị một phép đo có thể kiểm tra cách giải thích bằng thức ăn.
:::
