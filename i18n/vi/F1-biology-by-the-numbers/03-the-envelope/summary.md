---
title: Tóm tắt
source: content/F1-biology-by-the-numbers/03-the-envelope/summary.md
source_hash: 164b324f
translator: agent:f1-ch03
reviewed_by: ""
---

- Một [[fermi-estimate]] đạt tới một đại lượng không đo được bằng cách tách nó thành các thừa số bạn có thể đoán từng cái rồi nhân chúng (@def:f1-03-fermi-estimate). Nó nhắm tới [[order-of-magnitude]], không phải các chữ số. Câu hỏi của chính Fermi, những người lên dây đàn piano ở Chicago, rơi gần ba chục chỉ từ một chuỗi các thừa số thô (@est:f1-03-piano-tuners).
- Một phép tách tốt nêu các thừa số mà bạn có cảm giác về chúng, và các đơn vị phải xâu lại thành đơn vị của đáp số (@sec:split-into-factors). Số lá trên một cây tách thành số lá mỗi nhánh con, nhánh con mỗi nhánh, nhánh mỗi cành và cành mỗi cây, và các nhánh con, nhánh và cành đều triệt tiêu.
- Bạn có thể đặt một thấp và một cao trung thực cho một thừa số dễ hơn nhiều so với một điểm duy nhất (@sec:a-low-and-a-high). Hãy đánh giá cặp ngoặc theo tỉ số, không theo hiệu: rộng một hệ số vài lần là trung thực, còn một cặp ngoặc như 48 tới 52 là sự tự tin giả (@chk:f1-03-ratio-not-difference).
- [[geometric-mean]] của một thấp $a$ và một cao $b$ là $\sqrt{a \times b}$, giá trị cùng một hệ số trên thấp như dưới cao (@def:f1-03-geometric-mean). Nó là cái giữa thật của một cặp ngoặc và điểm giữa trên một thang lôgarit, một điều Tập Z chứng minh trong Lean (@rem:f1-03-log-midpoint). Với một cặp ngoặc 20 tới 80 nó cho 40, không phải trung bình 50 (@est:f1-03-geometric-mean).
- Phương pháp đầy đủ nhân các trung bình nhân của các thừa số để có ước lượng tốt nhất, và nhân mọi thấp và mọi cao để có [[honest-range]] của đáp số (@est:f1-03-leaves). Một cây lớn mang khoảng $1 \times 10^{5}$ lá, trung thực là giữa khoảng $6 \times 10^{3}$ và $2 \times 10^{6}$.
- Hãy kiểm một ước lượng từ một hướng thứ hai, qua một phép tách không chung thừa số nào (@sec:check-from-a-second-direction). Đếm số lá bằng cách phủ diện tích của tán bằng một chiếc lá cho khoảng $6 \times 10^{4}$, khớp với số đếm theo nhánh tới một hệ số nhỏ hơn hai (@est:f1-03-leaf-area).
- Một ước lượng mang qua các thang, từ các hạt trong một lọ tới các cây trên Trái Đất, miễn là bạn chỉnh lại các thừa số cho cỡ mới (@sec:estimates-across-scales). Hãy chấm một ước lượng theo tỉ số của ước lượng so với một số đếm thật; một tỉ số giữa một phần ba và ba là một thành công.

@fig:f1-03-summary đặt phương pháp lên một hình.

::: figure fig:f1-03-summary {fig=f1-03-summary width=0.9 alt="Phương pháp mặt sau phong bì hiện ra như một chuỗi bốn bước ngang qua trang. Bước một, tách: một hộp ghi số lá trên một cây rẽ thành bốn hộp nhỏ hơn, số lá mỗi nhánh con, nhánh con mỗi nhánh, nhánh mỗi cành, cành mỗi cây. Bước hai, kẹp: mỗi hộp nhỏ nhận một giá trị thấp và một cao, chẳng hạn 20 và 80. Bước ba, trung bình nhân: mỗi cặp ngoặc thu về trung bình nhân của nó, căn bậc hai của thấp nhân cao, cho 40, 20, 20, 6. Bước bốn, nhân: bốn trung bình nhân nhân lại thành khoảng mười mũ năm chiếc lá, viết với một khoảng từ sáu nghìn tới một triệu rưỡi bên dưới nó. Một mũi tên cong ghi kiểm từ một hướng thứ hai vòng ngược từ đáp số về một hình nhỏ vẽ một cái cây với lá trên mặt đất dưới nó."}
Mặt sau phong bì trên một hình. Tách đại lượng thành các thừa số, kẹp mỗi cái bằng một thấp và một cao, lấy trung bình nhân của mỗi cặp ngoặc, và nhân. Tích là ước lượng; các thấp và cao nhân lại cho khoảng của nó. Một lối thứ hai kiểm đáp số.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| ước lượng Fermi | @sec:the-piano-tuners-of-chicago |
| trung bình nhân | @sec:the-geometric-mean |

## Kí hiệu

| Kí hiệu | Nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $N$ | một số đếm đạt tới bằng một ước lượng, chẳng hạn số lá trên một cây | 1 | @sec:the-piano-tuners-of-chicago |
| $a$, $b$ | thấp và cao của một cặp ngoặc | 1 | @sec:the-geometric-mean |
| $A$ | một diện tích, chẳng hạn mặt của tán một cây | $\unit{m^2}$ | @sec:check-from-a-second-direction |

## Ôn lại

Hãy gấp sách lại và trả lời trên giấy. Hai câu cuối quay về các chương trước.

::: check chk:f1-03-recall
1. Một ước lượng Fermi là gì, và nó nhắm làm đúng cái gì?
2. Vì sao đặt một thấp và một cao cho một thừa số lại dễ hơn nêu một giá trị duy nhất?
3. Trung bình nhân của một thấp $a$ và một cao $b$ là gì, dưới dạng một công thức?
4. Vì sao lấy trung bình nhân của một cặp ngoặc chứ không phải trung bình thường?
5. Trong phương pháp đầy đủ, bạn có ước lượng tốt nhất thế nào và có khoảng của nó thế nào?
6. Kiểm một ước lượng từ một hướng thứ hai nghĩa là gì, và khi nào hai lối khớp nhau?
7. Bạn chấm một ước lượng Fermi so với một số đếm thật thế nào?
8. Vì sao một ước lượng bốn thừa số mang một khoảng một hệ số mười hoặc hơn về mỗi phía?
9. Có bao nhiêu bậc độ lớn ngăn cách 100 với 100000? (Tập F1, Chương 1.)
10. Một khoảng trung thực là gì, và khoảng trung thực của số tế bào trong một cơ thể là gì? (Tập F1, Chương 2.)
:::
