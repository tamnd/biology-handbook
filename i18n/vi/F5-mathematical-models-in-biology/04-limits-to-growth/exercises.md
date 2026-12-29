---
title: Bài tập
source: content/F5-mathematical-models-in-biology/04-limits-to-growth/exercises.md
source_hash: "de49fac1"
translator: agent:f5-ch04
reviewed_by: ""
---

Một máy tính bỏ túi là đủ. Chỗ nào con số là bịa ra, đề bài sẽ nói rõ.

::: exercise exr:f5-04-fill-the-table {level=1 kind=computation}
Một cái bát có chỗ cho 80 con rận nước. Khi không chen chúc, mỗi con tạo ra 0,5 con mới mỗi ngày (các con số là bịa ra). Bạn bắt đầu với 8 con và dùng quy tắc phần còn trống với những bước một ngày.

1. Lập một bảng cho ngày 0 tới ngày 3 với số con, phần còn trống, số con mới của mỗi con và số con mới trong ngày.
2. Nếu không có giới hạn thì tới ngày 3 có bao nhiêu con?
:::

::: exercise exr:f5-04-units-of-rules {level=1 kind=derivation}
Hai người bạn đề nghị những quy luật khác cho sự chen chúc, với $N$ và $K$ là số đếm và $r$ tính theo mỗi ngày. Quy luật (a) là $dN/dt = r N - N^2$, và quy luật (b) là $dN/dt = r N (K - N)$.

1. Trong quy luật nào thì các đơn vị không khớp nhau?
2. Trong quy luật (b), tăng trưởng của mỗi cá thể là gì khi $N$ nhỏ? Hằng số $r$ phải có đơn vị gì để kết quả tính theo mỗi ngày?
:::

::: exercise exr:f5-04-pond-riddle {level=1 kind=estimation}
Trong câu đố, mảng bèo rộng gấp đôi sau mỗi ngày và phủ kín ao vào ngày 30.

1. Phần nào của ao được phủ vào ngày 25, và vào ngày 20?
2. Ao rộng 1 000 mét vuông, và một cánh bèo phủ khoảng 10 milimét vuông. Bao nhiêu cánh bèo thì phủ kín ao?
3. Câu đố bắt đầu với bao nhiêu cánh bèo vào ngày 0? Khởi đầu ấy có tin được không?
4. Hãy nói trong một câu phương trình logistic thay đổi điều gì về tuần cuối.
:::

::: exercise exr:f5-04-yeast-hours {level=1 kind=computation}
Hãy dùng @eq:f5-04-solution với $r = 0.53$ mỗi giờ, $K = 665$ và $N_0 = 9.6$.

1. Tìm lượng nấm men ở giờ 5 và ở giờ 10.
2. Các số đọc là 119,1 và 513,3. Mô hình lệch khỏi mỗi số bao nhiêu phần trăm?
:::

::: exercise exr:f5-04-carlson-table {level=2 kind=data}
Các số đọc của Carlson từ giờ 7 tới giờ 12 là 257,3, 350,7, 441,0, 513,3, 559,7 và 594,8 đơn vị.

1. Với mỗi giờ trong năm giờ ấy, hãy tìm lượng thay đổi, lượng trung bình và tăng trưởng của mỗi đơn vị.
2. Vẽ năm điểm và kẻ một đường thẳng bằng mắt. Đọc $r$ và $K$.
3. Số $r$ của bạn khác với 0,53 mỗi giờ. Bạn sẽ cần những số đọc nào trong bảng đầy đủ để tìm $r$ tốt hơn, và vì sao?
:::

::: exercise exr:f5-04-ten-to-ninety {level=2 kind=derivation}
1. Chứng tỏ rằng thời gian đi từ 10 phần trăm tới 90 phần trăm của $K$ là $2 \ln 9 / r$. (Hãy dùng $q$.)
2. Tìm thời gian ấy cho nấm men, và cho bèo tấm với $r = 0.4$ mỗi ngày.
3. Cả $K$ lẫn $N_0$ đều không có trong công thức. Hãy nói bằng lời điều đó có nghĩa gì với hai cái đĩa rộng hẹp khác nhau.
:::

::: exercise exr:f5-04-shade {level=2 kind=derivation}
Trong một cái đĩa, $b_0 = 0.45$, $d_0 = 0.05$ mỗi ngày, $b_1 = 0.002$ và $d_1 = 0$ (các con số là bịa ra).

1. Tìm $r$ và $K$. Ở mức trần, mỗi ngày có bao nhiêu cánh bèo nảy ra và bao nhiêu cánh chết?
2. Cái đĩa thứ hai có $b_0 = 0.45$, $d_0 = 0.05$, $b_1 = 0$ và $d_1 = 0.002$. Chứng tỏ rằng hai đĩa đi theo cùng một đường cong.
3. Ở mức trần, bạn sẽ đếm gì để phân biệt hai đĩa?
:::

::: exercise exr:f5-04-harvest {level=2 kind=derivation}
Mỗi ngày bạn vớt đi một phần $h$ số cánh bèo trên ao. Quy luật bây giờ là $dN/dt = r N (1 - N/K) - h N$, với $h$ nhỏ hơn $r$.

1. Ao đứng yên ở con số nào lớn hơn không?
2. Ở con số ấy, mỗi ngày bạn vớt được bao nhiêu cánh bèo?
3. Với $h$ nào thì bạn vớt được nhiều nhất, và đó là bao nhiêu?
4. Điều gì xảy ra khi $h$ lớn hơn $r$?
:::

::: exercise exr:f5-04-too-many {level=2 kind=computation}
Bạn đổ 300 cánh bèo vào cái đĩa có $r = 0.4$ mỗi ngày và $K = 200$.

1. Tìm $q_0$. Dấu của nó có nghĩa gì?
2. Sau 1, 2 và 5 ngày có bao nhiêu cánh bèo?
3. Khi nào thì một nửa của 100 cánh bèo dư đã mất đi?
:::

::: exercise exr:f5-04-verhulst-points {level=2 kind=computation}
Verhulst tìm mức trần từ ba lần đếm cách đều nhau về thời gian. Với nghiệm của phương trình logistic, nó là
$$ K = \frac{N_1\,(N_0 N_1 + N_1 N_2 - 2 N_0 N_2)}{N_1^2 - N_0 N_2}. $$

1. Các lần đếm của nước Bỉ năm 1815, 1830 và 1845 là 3,627, 4,247 và 4,801 triệu. Tìm $K$.
2. Bây giờ cho lần đếm cuối là 4,849 triệu, nhiều hơn một phần trăm. Tìm lại $K$.
3. Bạn rút ra điều gì về mức trần?
:::

::: exercise exr:f5-04-census-table {level=2 kind=data}
Bảng này cho số dân Hoa Kỳ (48 bang và thủ đô) và đường cong năm 1920, tính bằng triệu người.

| Năm | 1910 | 1930 | 1950 | 1970 | 1990 | 2010 |
| --- | --- | --- | --- | --- | --- | --- |
| Đếm được | 92,0 | 122,8 | 150,7 | 202,1 | 247,1 | 306,7 |
| Đường cong | 92,0 | 122,4 | 148,7 | 167,9 | 180,4 | 187,9 |

1. Trong mỗi năm, số đếm được khác đường cong bao nhiêu phần trăm?
2. Đất nước tăng thêm nhiều nhất trong quãng hai mươi năm nào, theo đường cong và theo số đếm?
3. Một người đọc năm 1950 nói: "Định luật tăng trưởng đã được chứng minh." Hãy viết một câu trả lời dài hai câu.
:::

::: exercise exr:f5-04-room-food-waste {level=2 kind=context}
Một cốc bèo tấm đông đã ngừng lớn. Ba câu chuyện tranh nhau: các cây che bóng nhau, nước đã cạn chất khoáng, hay bèo đã thải ra nước một thứ có hại.

1. Với mỗi câu chuyện, hãy nêu một việc bạn có thể làm với cái cốc để tăng trưởng bắt đầu lại, nếu câu chuyện ấy đúng.
2. Trong ba phép thử của bạn, phép nào không phân biệt được hai câu chuyện? Hãy sửa nó.
3. Đối chứng là gì?
:::

::: exercise exr:f5-04-followers {level=1 kind=context}
Một trang tin viết: "Số người dùng ứng dụng mới tuân theo chính xác định luật tăng trưởng. Đường cong khớp với sai số một phần trăm. Nó sẽ dừng ở 80 triệu." Đồ thị cho thấy một đường cứ uốn lên từ đầu tới cuối. Hãy dùng ba câu hỏi của @sec:forecasts-that-failed. Bạn tin điều gì, và không tin điều gì?
:::

::: exercise exr:f5-04-gompertz-top {level=3 kind=derivation}
Với quy luật Gompertz, $dN/dt = k N \ln (K/N)$:

1. Tìm con số mà ở đó quần thể tăng nhanh nhất.
2. Tìm tốc độ ở đó, và so vị trí ấy với vị trí của phương trình logistic.
3. Tăng trưởng của mỗi cá thể ra sao khi $N$ tiến về không? Vì sao đó là một điểm yếu của quy luật này với những quần thể nhỏ?
:::

::: exercise exr:f5-04-symmetry {level=3 kind=derivation}
Chứng tỏ rằng đường cong logistic đối xứng qua điểm giữa của nó: phần lượng vượt trên $K/2$ ở thời điểm sau $t_{1/2}$ một khoảng $s$ bằng phần lượng còn thiếu so với $K/2$ ở thời điểm trước đó một khoảng $s$. Rồi hãy thử trên các số đọc của Carlson, với điểm giữa ở giờ 8. Bạn so những cặp giờ nào, và mỗi cặp phải có tổng bằng bao nhiêu?
:::
