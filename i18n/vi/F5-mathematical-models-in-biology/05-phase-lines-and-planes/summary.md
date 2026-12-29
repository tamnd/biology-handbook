---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/05-phase-lines-and-planes/summary.md
source_hash: "cae8c954"
translator: agent:f5-ch05
reviewed_by: ""
---

@fig:f5-05-summary gói chương này trong ba bức tranh.

::: figure fig:f5-05-summary {fig=f5-05-summary width=1 alt="Ba phần hình. Phần a: một đường cong tốc độ với ba chỗ cắt nằm trên một đường thẳng có một vòng tròn đặc ở 0, một vòng tròn rỗng ở A và một vòng tròn đặc ở K, với các mũi tên ở giữa. Phần b: một mặt phẳng với một đường nét liền và một đường đứt nét cắt nhau ở một vòng tròn đặc, các mũi tên thẳng đứng trên đường thứ nhất và nằm ngang trên đường thứ hai. Phần c: một mặt phẳng với một vòng tròn rỗng trên một đường chấm nằm xiên, và các đường đi tách ra hai phía, mỗi phía tới một vòng tròn đặc."}
(a) Một con số: các dấu cho mũi tên, và $A$ là một kích thước tới hạn. (b) Hai con số: mũi tên thẳng đứng trên một đường nullcline, mũi tên nằm ngang trên đường kia, và một điểm bất động ở nơi chúng cắt nhau. (c) Một điểm yên ngựa và đường tới hạn của nó.
:::

Trên đường pha, bạn vẽ mũi tên sang phải ở nơi tốc độ trên không và sang trái ở nơi tốc độ dưới không (@def:f5-05-phase-line). Một vòng tròn đánh dấu một điểm bất động, đặc khi nó hút và rỗng khi nó đẩy (@sec:a-phase-line-for-a-pond). Với một con số, và một tốc độ không phụ thuộc vào điều gì khác, trạng thái không bao giờ quay lại (@prop:f5-05-no-turn).

Ở gần một điểm bất động, một độ lệch nhỏ đi theo $u_0\,e^{s t}$, trong đó $s$ là độ dốc của tốc độ (@der:f5-05-small-gap). Độ dốc dưới không nghĩa là ổn định, và $1/\lvert s \rvert$ là thang thời gian của sự trở về. Với các quy tắc theo bước thì phép thử lại khác (@sec:the-slope-where-change-stops).

Nơi các thành viên của một quần thể giúp nhau, những nhóm nhỏ nhất có thể co lại (@def:f5-05-allee-effect). Khi ấy có một kích thước tới hạn, là một điểm bất động không ổn định (@prin:f5-05-critical-size). Nấm men sống bằng đường ăn có một kích thước như thế (@ev:f5-05-yeast-start), và những đàn mới còn nhỏ của một loài bướm đêm thất bại thường hơn những đàn lớn (@ev:f5-05-moth-colonies).

Với hai con số, một trạng thái là một điểm trong mặt phẳng pha, và sự thay đổi của nó là một mũi tên có hai phần, mỗi phương trình cho một phần (@def:f5-05-phase-plane, @sec:two-numbers-make-a-phase-plane). Đường nullcline là nơi một trong hai con số dừng lại (@def:f5-05-nullcline). Hãy vẽ cả hai loại, thử một điểm trong mỗi vùng, rồi đi theo các mũi tên (@mech:f5-05-nullclines).

Trong mặt phẳng, một điểm bất động có thể là một nút, một xoắn hay một điểm yên ngựa. Bốn độ dốc quyết định: nó ổn định khi $a + d < 0$ và $a d - b c > 0$ (@prop:f5-05-four-slopes). Qua một điểm yên ngựa có đường tới hạn, tức đường phân cách, nó chia các điểm xuất phát (@fig:f5-05-flower-and-bee, @sec:stability-in-the-phase-plane).

Những mẻ hỗn hợp gồm kẻ làm và kẻ hưởng đã cho thấy một mặt phẳng như thế (@ev:f5-05-yeast-plane). Một thay đổi đột ngột giết năm trong sáu mẻ, và cùng thay đổi ấy qua hai bước không giết mẻ nào (@fig:f5-05-yeast-plane).

Mặt phẳng pha dùng được cho protein, cho cây cối và cho các tỉ lệ (@sec:phase-lines-across-scales). Nó bỏ qua đồng hồ (@sec:phase-lines-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| đường pha | @sec:a-phase-line-for-a-pond |
| hiệu ứng Allee | @sec:a-critical-size-for-yeast-and-moths |
| mặt phẳng pha | @sec:two-numbers-make-a-phase-plane |
| đường nullcline (nullcline) | @sec:nullclines-step-by-step |
| đường phân cách (separatrix) | @sec:nullclines-step-by-step |

## Kí hiệu

| Kí hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $N$ | số cá thể trong một quần thể | @sec:a-phase-line-for-a-pond |
| $t$ | thời gian | @sec:a-phase-line-for-a-pond |
| $r$ | tốc độ tăng trưởng tính trên mỗi cá thể | @sec:a-phase-line-for-a-pond |
| $K$ | sức chứa của môi trường | @sec:a-phase-line-for-a-pond |
| $f$ | tốc độ thay đổi, là hàm số của trạng thái | @sec:the-slope-where-change-stops |
| $u$ | độ lệch giữa trạng thái và một điểm bất động | @sec:the-slope-where-change-stops |
| $s$ | độ dốc của tốc độ tại một điểm bất động | @sec:the-slope-where-change-stops |
| $A$ | kích thước tới hạn của một quần thể | @sec:a-critical-size-for-yeast-and-moths |
| $x$, $y$ | các biến trạng thái của một hệ có hai con số | @sec:two-numbers-make-a-phase-plane |
| $v$ | độ lệch của biến trạng thái thứ hai | @sec:stability-in-the-phase-plane |
| $a$, $b$, $c$, $d$ | bốn độ dốc của hai tốc độ | @sec:stability-in-the-phase-plane |
| $m$ | độ nghiêng của một đường đi thẳng | @sec:stability-in-the-phase-plane |

## Nhớ lại

Ba câu cuối trở về các chương trước.

::: check chk:f5-05-recall
1. Bạn tìm hướng của một mũi tên trên đường pha bằng cách nào?
2. Vòng tròn đặc và vòng tròn rỗng nghĩa là gì?
3. Độ dốc của tốc độ tại một điểm bất động là $-0.1$ mỗi ngày. Điều gì xảy ra với một độ lệch bằng 10, và trong bao lâu?
4. Kích thước tới hạn là gì, và nó là loại điểm bất động nào?
5. Hai phần của một mũi tên trong mặt phẳng pha nghĩa là gì?
6. Trên đường nullcline của $x$, các mũi tên thẳng đứng hay nằm ngang?
7. $a d - b c < 0$ cho bạn biết điều gì?
8. Khi nào một điểm bất động của quy tắc theo bước ổn định? (Chương 2, Những bước rời rạc.)
9. Một con số được làm ra với tốc độ không đổi và mất đi theo những phần bằng nhau. Mức nghỉ của nó là bao nhiêu? (Chương 3, Tốc độ thay đổi.)
10. Biến trạng thái và tham số khác nhau ở đâu? (Chương 1, Mô hình dùng để làm gì.)
:::
