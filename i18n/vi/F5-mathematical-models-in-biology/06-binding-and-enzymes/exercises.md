---
title: Bài tập
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/exercises.md
source_hash: "115fb16e"
translator: agent:f5-ch06
reviewed_by: ""
---

Một chiếc máy tính bỏ túi là đủ cho mọi bài. Hãy ghi đơn vị, và thử mỗi công thức ở một giới hạn.

::: exercise exr:f5-06-thick-scent {level=1 kind=computation}
Mùi quanh một tế bào nấm men có nồng độ \qty{66}{nmol/L}, và $K_\mathrm{d}$ là \qty{22}{nmol/L}. Khi cân bằng, bao nhiêu phần số thụ thể đầy? Trong 13 000 cái thì đó là bao nhiêu cái? Nếu mùi mạnh gấp đôi thì có thêm bao nhiêu cái đầy?
:::

::: exercise exr:f5-06-half-time {level=1 kind=computation}
Một phân tử giống thuốc (con số bịa ra) gắn vào với $k_\mathrm{on} = \qty{1.0e6}{L/(mol.s)}$ và rời ra với $k_\mathrm{off} = \qty{0.010}{1/s}$.

1. $K_\mathrm{d}$ bằng bao nhiêu?
2. Ligand có nồng độ đúng bằng $K_\mathrm{d}$. Sau bao lâu thì một nửa khoảng cách đã khép lại?
3. Bây giờ ligand bị rửa đi. Bao lâu thì một nửa số cặp biến mất?
:::

::: exercise exr:f5-06-swallowed-pairs {level=1 kind=derivation}
Một tế bào kéo mỗi thụ thể đầy vào trong với tốc độ $g$. Nó gỡ ligand ra và lập tức đưa thụ thể rỗng trở lại bề mặt. Hãy vẽ các ô và mũi tên. Viết phương trình cho $C$, và tìm điểm nửa mới.
:::

::: exercise exr:f5-06-which-is-fast {level=1 kind=context}
Hãy nêu phần nhanh và phần chậm, và nói phần nào đi theo phần nào.

1. Số khách trong một quán cà phê, và số người sống trong thị trấn.
2. Oxygen trên haemoglobin trong máu của một người leo núi, và lượng haemoglobin mà cơ thể đã làm ra.
3. Mật trong một bông hoa, và số ong trên bông hoa ấy, khi một con ong hút cạn một bông hoa trong một lần ghé.
:::

::: exercise exr:f5-06-first-bite {level=1 kind=computation}
Một enzyme (con số bịa ra) có $k_1 = 10$ cho mỗi µmol/L và mỗi giây, $k_{-1} = \qty{100}{1/s}$ và $k_2 = \qty{50}{1/s}$. Có \qty{0.5}{µmol/L} enzyme ấy, và \qty{5}{µmol/L} cơ chất.

1. Tính $K_\mathrm{d}$, $K_\mathrm{M}$ và $V_\mathrm{max}$.
2. Tính độ lớn $\varepsilon$ của miếng cắn đầu tiên. Bạn có được dùng lối tắt không?
3. Tốc độ ban đầu là bao nhiêu?
:::

::: exercise exr:f5-06-yeast-balls {level=2 kind=data}
Kate Andrews và các đồng sự nhốt men vào những viên thạch nhỏ rồi thả chúng vào peroxide. Một viên chìm xuống rồi lại nổi lên. Trong peroxide có nồng độ 1,0 (tính theo nồng độ trong chai), các thời gian là 9, 9, 10, 11 và 11 giây. Ở nồng độ 0,2, chúng là 24, 25, 26, 26 và 27 giây [@andrews2019].

1. Lấy các trung vị. Hai nồng độ khác nhau bao nhiêu lần, và hai tốc độ khác nhau bao nhiêu lần?
2. Điểm nửa nào trong đường cong Michaelis-Menten khớp với cả hai trung vị?
3. Thời gian đo được gồm cả lúc chìm. Điều đó đẩy câu trả lời của bạn về phía nào?
:::

::: exercise exr:f5-06-two-papers {level=2 kind=data}
Với alpha-factor, Raths và các đồng sự đo được $k_\mathrm{on} = \qty{4.9e4}{L/(mol.s)}$ và $k_\mathrm{off} = \qty{1.1e-3}{1/s}$ [@raths1988]. Trong mô hình của mình, Yi và các đồng sự dùng $k_\mathrm{on} = \qty{2e6}{L/(mol.s)}$ và $k_\mathrm{off} = \qty{1e-2}{1/s}$ [@yi2003].

1. Với mỗi cặp số, hãy tính $K_\mathrm{d}$, phần đầy ở \qty{10}{nmol/L} và thời gian để một nửa khoảng cách khép lại.
2. Phép đo nào phân biệt được hai bên rõ nhất?
:::

::: exercise exr:f5-06-line-of-rates {level=2 kind=data}
Trong một ví dụ với các con số bịa ra, người ta thêm một ligand ở bốn nồng độ, và đọc tốc độ đi tới cân bằng từ mỗi đường cong.

| Ligand (nmol/L) | 5 | 10 | 20 | 40 |
| --- | ---: | ---: | ---: | ---: |
| Tốc độ (1/s) | 0,00125 | 0,00150 | 0,00200 | 0,00300 |

Hãy tìm $k_\mathrm{on}$, $k_\mathrm{off}$ và $K_\mathrm{d}$. Điểm thứ năm ở \qty{400}{nmol/L} cho \qty{0.0060}{1/s}. Mô hình chờ đợi số nào ở đó, và bạn kết luận gì?
:::

::: exercise exr:f5-06-wrong-guest {level=2 kind=derivation}
Một phân tử I trông giống cơ chất. Nó ngồi vào đúng chỗ ấy của enzyme, rồi lại rời đi mà không hề thay đổi. Một phân tử như vậy là một [[competitive-inhibitor>|chất ức chế cạnh tranh]]. Nó gắn vào nhanh, với hằng số phân li $K_\mathrm{I}$. Nồng độ I tự do được giữ ở $I$.

1. Viết $D$ cho các cặp gồm enzyme và I. Hãy biểu diễn $D$ theo enzyme tự do $E$.
2. Bây giờ toàn bộ enzyme là $E_0 = E + C + D$. Hãy đi lại @der:f5-06-mm, và tìm $v$.
3. Trong hai con số của đường cong, con số nào đã đổi? Điều gì xảy ra khi $S$ lớn hơn điểm nửa rất nhiều?
:::

::: exercise exr:f5-06-crowded-flask {level=2 kind=estimation}
Trong @est:f5-06-ligand-used, các tế bào giữ một phần 200 của mùi. Trong một mililít phải có bao nhiêu tế bào thì các cặp mới giữ một phần mười của mùi, ở \qty{22}{nmol/L} và với một nửa trong số 13 000 thụ thể đang đầy?
:::

::: exercise exr:f5-06-fly-border {level=2 kind=computation}
Trong trứng của ruồi giấm, Bicoid giảm dọc theo trứng như $\mathrm{e}^{-s/\lambda}$, trong đó $s$ là khoảng cách tới đầu trước và $\lambda$ vào khoảng \qty{100}{µm}. Một gene đáp ứng theo một hàm Hill có số mũ 5 [@gregor2007]. Trứng dài khoảng \qty{500}{µm}.

1. Giữa chỗ có 90 phần trăm đáp ứng và chỗ có 10 phần trăm, Bicoid giảm bao nhiêu lần?
2. Hai chỗ ấy cách nhau bao xa? Đó là bao nhiêu phần của trứng?
3. Với số mũ 1 thì chúng cách nhau bao xa?
:::

::: exercise exr:f5-06-twenty-sites {level=2 kind=context}
Một tờ báo viết: "Động cơ của vi khuẩn có số mũ Hill bằng 20. Điều này cho thấy có đúng 20 phân tử tín hiệu gắn vào nó trong cùng một khoảnh khắc." Hãy đánh giá cả hai phần của câu thứ hai. Từ số mũ, người ta được phép kết luận gì?
:::

::: exercise exr:f5-06-time-of-a-run {level=3 kind=derivation}
Bắt đầu từ @eq:f5-06-reduced. Hãy đưa mọi $S$ về một vế rồi lấy tích phân từ lúc bắt đầu tới thời điểm $t$.

1. Chỉ ra rằng $K_\mathrm{M} \ln(S_0/S) + (S_0 - S) = V_\mathrm{max}\,t$.
2. Với cái bình của chương này, $K_\mathrm{M} = 30$, $V_\mathrm{max} = 2$ và $S_0 = 30$. Khi nào thì một nửa cơ chất đã dùng hết? Khi nào thì chín phần mười đã dùng hết?
3. Phương trình trở thành gì khi $S_0$ nhỏ hơn $K_\mathrm{M}$ rất nhiều? Và khi nó lớn hơn rất nhiều?
:::

::: exercise exr:f5-06-round-corner {level=3 kind=derivation}
Đường cong của chiếc lá ngoặt ở một RuBP cho mỗi trung tâm. Góc ngoặt ấy tròn tới mức nào? Cho tổng RuBP bằng số trung tâm, $S_\mathrm{T} = E_0$, và gọi $y$ là phần trung tâm đầy.

1. Chỉ ra rằng $K_\mathrm{M}\,y = E_0\,(1 - y)^2$.
2. Tính $y$ cho chiếc lá, với \qty{4}{mmol/L} trung tâm và $K_\mathrm{M}$ bằng \qty{0.02}{mmol/L}.
3. Chỉ ra rằng $y$ xấp xỉ $1 - \sqrt{K_\mathrm{M}/E_0}$ khi $K_\mathrm{M}$ nhỏ hơn $E_0$ rất nhiều.
:::

::: exercise exr:f5-06-tired-enzyme {level=3 kind=context}
Trong peroxide đặc, catalase của nấm men mất dần hoạt tính. Hãy lên kế hoạch cho một phiên bản của bài thực hành có thể tách hai điều này: đường cong uốn vì enzyme đã đầy, và đường cong uốn vì enzyme đang bị hại. Hãy nói bạn thay đổi cái gì, giữ cố định cái gì, đối chứng là gì, và kết quả nào nói lên lí do nào. Không dùng peroxide trên 3 phần trăm.
:::
