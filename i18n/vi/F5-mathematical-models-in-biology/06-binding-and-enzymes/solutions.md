---
title: Lời giải
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/solutions.md
source_hash: "fab18e75"
translator: agent:f5-ch06
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f5-06-ready
1. 120 con. Khi cân bằng, mỗi giờ có 60 con tới và 60 con đi, và 60 là một nửa của 120.
2. Chỉ vào hằng số tốc độ: nó bằng 0,693 chia cho tốc độ. Nó không phụ thuộc vào lượng đang có.
3. Nó tỉ lệ với từng nồng độ trong hai nồng độ, nên nó bằng một hằng số tốc độ nhân với tích của chúng.
4. Một phần triệu mol trong một lít. Đó là \qty{1000}{nmol/L}.
5. $y = 3 - 3y$, nên $4y = 3$ và $y = 0.75$.
:::

## Tự kiểm tra

::: answer chk:f5-06-still-moving
Có. Mỗi thụ thể cứ đầy rồi lại rỗng, hết lần này tới lần khác. Bằng nhau là hai dòng: số thụ thể được lấp đầy trong một phút và số thụ thể trở nên rỗng trong một phút.
:::

::: answer chk:f5-06-three-quarters
Giải $L/(K_\mathrm{d} + L) = 3/4$. Ta được $4L = 3K_\mathrm{d} + 3L$, nên $L = 3K_\mathrm{d}$. Với chín phần mười, các bước ấy cho $L = 9K_\mathrm{d}$.
:::

::: answer chk:f5-06-why-sum
Đúng là rời ra làm mức cân bằng thấp xuống. Nhưng một mức thấp hơn thì tới sớm hơn, và mọi thay đổi của thế cân bằng được truyền đi nhanh hơn. Tốc độ đi tới cân bằng là tổng $k_\mathrm{on}L + k_\mathrm{off}$, nên rời ra nhiều hơn làm nó lớn hơn.
:::

::: answer chk:f5-06-wash
Không có ligand thì tốc độ là $k_\mathrm{off} = \qty{0.0011}{1/s}$. Từ một nửa xuống một phần tư là một lần thời gian bán huỷ: $0.693/0.0011 = 630$ giây, tức 10,5 phút.
:::

::: answer chk:f5-06-name-clocks
Nhanh: số bọt khí trong ly. Chậm: lượng khí còn hoà tan trong nước. Có thể đặt số bọt vào trạng thái tựa ổn định. Số bọt suy ra được từ lượng khí còn lại ở thời điểm ấy.
:::

::: answer chk:f5-06-same-curve
$C$ ứng với $v$, $R_\mathrm{T}$ với $V_\mathrm{max}$, $L$ với $S$, và $K_\mathrm{d}$ với $K_\mathrm{M}$. Cái mới là cặp có thêm một lối ra thứ hai, nên $k_2$ có mặt trong điểm nửa, và cả trong tốc độ cao nhất.
:::

::: answer chk:f5-06-double-enzyme
$V_\mathrm{max} = k_2 E_0$ tăng gấp đôi. $K_\mathrm{M}$ chỉ gồm các hằng số tốc độ, nên nó giữ nguyên.
:::

::: answer chk:f5-06-epsilon-by-hand
Được. $\varepsilon = 1/(50 + 0.5) = 0.02$, là số nhỏ. Enzyme chỉ giữ 2 phần trăm cơ chất, dù enzyme nhiều hơn cơ chất.
:::

::: answer chk:f5-06-disc-rate
$25/10 = 2.5$ lần. Bạn giả định rằng cả hai đĩa cần cùng một lượng khí để nổi lên, và rằng thời gian chìm cùng lúc chờ bọt khí đầu tiên thì ngắn.
:::

::: answer chk:f5-06-half-the-yeast
Một nửa enzyme cho một nửa tốc độ ở mọi nồng độ, nên mọi thời gian tăng gấp đôi. $V_\mathrm{max}$ còn một nửa và $K_\mathrm{M}$ giữ nguyên. Trên tờ giấy vẽ nồng độ nhân thời gian, đường thẳng dốc gấp đôi và có chân cao gấp đôi.
:::

::: answer chk:f5-06-hill-half
Tại 10, nó bằng một nửa. Tại 20, đầu vào gấp đôi điểm nửa, và $2^3 = 8$, nên giá trị là $8/9 = 0.89$.
:::

::: answer chk:f5-06-hill-factor-three
$81^{1/3} = 4.33$. Với 5 lần: $n = \ln 81/\ln 5 = 4.394/1.609 = 2.73$.
:::

::: answer chk:f5-06-hunter
$V_\mathrm{max}$ là số con mồi mà một con thú ăn trong một ngày khi chỗ nào cũng có mồi và nó không bao giờ phải tìm. $K_\mathrm{M}$ là mật độ con mồi mà ở đó nó ăn được một nửa số ấy, vì nó mất một nửa thời gian để tìm.
:::

## Nhắc lại

::: answer chk:f5-06-recall
1. $\mathrm{d}C/\mathrm{d}t = k_\mathrm{on}L(R_\mathrm{T} - C) - k_\mathrm{off}C$: những thụ thể trống bắt được một ligand, trừ đi những cặp tan ra.
2. $3/(1 + 3) = 3/4$.
3. Khoảng cách khép lại với tốc độ $k_\mathrm{on}L + k_\mathrm{off}$, và số này tăng theo lượng ligand.
4. Một phần nhanh đứng gần cái mức mà các dòng của nó sẽ đạt tới nếu các phần chậm được giữ đứng yên. Nó không có nghĩa là chẳng có gì thay đổi.
5. $K_\mathrm{M} = (k_{-1} + k_2)/k_1$. Nó gần bằng $K_\mathrm{d} = k_{-1}/k_1$ khi $k_2$ nhỏ so với $k_{-1}$.
6. $\varepsilon = E_0/(K_\mathrm{M} + S_0)$, phần cơ chất mà enzyme cắn mất lúc đầu.
7. $81^{1/4} = 3$.
8. Ở $k/g$, nơi $k$ bằng $g$ nhân với mức ấy.
9. Khi nó bằng một nửa sức chứa.
10. Đó là đường mà trên đó một trong các biến không thay đổi. Ở chỗ các đường nullcline của cả hai biến cắt nhau thì không biến nào thay đổi, và đó là một điểm bất động.
:::

## Bài tập

::: answer exr:f5-06-thick-scent
0,75, tức 9 750 thụ thể. Với mùi mạnh gấp đôi thì 0,857, tức 11 143, nhiều hơn khoảng 1 390 cái.
:::

::: solution exr:f5-06-thick-scent
$66/(22 + 66) = 0.75$, và $13000 \times 0.75 = 9750$. Với \qty{132}{nmol/L}, phần đầy là $132/(22 + 132) = 6/7 = 0.857$, và $13000 \times 6/7 = 11143$. Tăng mùi lên gấp đôi chỉ lấp thêm khoảng một phần bảy. Giới hạn: khi $L$ cực lớn, phần đầy bằng 1, và cả 13 000 thụ thể đều đầy.
:::

::: answer exr:f5-06-half-time
1. \qty{10}{nmol/L}. 2. Khoảng 35 giây. 3. Khoảng 69 giây.
:::

::: solution exr:f5-06-half-time
1. $0.010/(1.0 \times 10^6) = 1.0 \times 10^{-8}$, tính bằng mol/L.
2. Tại $L = K_\mathrm{d}$, tích $k_\mathrm{on}L$ bằng $k_\mathrm{off}$, nên tốc độ là $0.010 + 0.010 = 0.020$ mỗi giây. Một nửa khoảng cách khép lại trong $0.693/0.020 = 34.7$ giây.
3. Không có ligand thì chỉ còn việc rời ra: $0.693/0.010 = 69.3$ giây. Lâu gấp đôi, vì trong hai tốc độ bằng nhau đã mất một.
:::

::: answer exr:f5-06-swallowed-pairs
$\mathrm{d}C/\mathrm{d}t = k_\mathrm{on} L (R_\mathrm{T} - C) - (k_\mathrm{off} + g)\,C$. Điểm nửa là $(k_\mathrm{off} + g)/k_\mathrm{on}$.
:::

::: solution exr:f5-06-swallowed-pairs
Hai ô, thụ thể trống và các cặp. Một mũi tên liền đi từ trống tới cặp. Hai mũi tên đi ngược lại: rời ra, $k_\mathrm{off} C$, và con đường qua bên trong tế bào, $g C$. Cả hai dòng ra đều tỉ lệ với $C$, nên chúng cộng lại. Phương trình có dạng của @eq:f5-06-binding với $k_\mathrm{off} + g$ ở chỗ của $k_\mathrm{off}$, và các bước của @der:f5-06-level cho điểm nửa. Với $g = 0$, nó lại là $K_\mathrm{d}$. Enzyme của chương này cũng là mô hình ấy: ở đó lối ra thứ hai làm ra một sản phẩm.
:::

::: answer exr:f5-06-which-is-fast
1. Nhanh: khách; chậm: người trong thị trấn. 2. Nhanh: oxygen trên haemoglobin; chậm: lượng haemoglobin. 3. Ở đây mật trong một bông hoa thay đổi nhanh như lũ ong, nên không cái nào đi theo cái nào.
:::

::: solution exr:f5-06-which-is-fast
1. Khách tới rồi đi trong vòng một giờ, còn một thị trấn lớn lên qua nhiều năm. Vậy số khách đi theo thị trấn.
2. Oxygen gắn vào và rời ra trong một nhịp thở, còn cơ thể thay đổi lượng haemoglobin của nó qua nhiều tuần. Vậy lượng oxygen được chở suy ra từ lượng haemoglobin của ngày hôm ấy.
3. Một lần ghé làm cạn bông hoa, nên mật và ong thay đổi trong cùng vài giây. Chỉ có một đồng hồ thì không có trạng thái tựa ổn định. Với cả một hàng hoa thì khác, như trong câu chuyện về hàng oải hương: ở đó một lần ghé chỉ lấy một phần tí hon của kho. Độ lớn của miếng cắn đầu tiên quyết định điều này.
:::

::: answer exr:f5-06-first-bite
1. $K_\mathrm{d} = 10$, $K_\mathrm{M} = 15$, cả hai tính bằng µmol/L, và $V_\mathrm{max} = 25$ µmol/L trong một giây. 2. $\varepsilon = 0.025$, nên được. 3. 6,25 µmol/L trong một giây.
:::

::: solution exr:f5-06-first-bite
1. $100/10 = 10$ và $(100 + 50)/10 = 15$. Tốc độ cao nhất là $50 \times 0.5 = 25$.
2. $0.5/(15 + 5) = 0.025$. Enzyme cắn mất một phần bốn mươi cơ chất, nên lối tắt mắc sai số nhiều nhất là vài phần trăm.
3. $25 \times 5/(15 + 5) = 6.25$. Với tốc độ này, cái kho 5 dùng được khoảng một giây, còn enzyme được lấp đầy trong vài phần nghìn giây.
:::

::: answer exr:f5-06-yeast-balls
1. Hai nồng độ khác nhau 5 lần, hai tốc độ khác nhau 2,6 lần. 2. Khoảng 0,67, tính theo nồng độ trong chai. 3. Nó làm điểm nửa tính ra bị quá nhỏ.
:::

::: solution exr:f5-06-yeast-balls
1. Các trung vị là 10 và 26 giây. Các tốc độ là $1/10$ và $1/26$, và tỉ số của chúng là $26/10 = 2.6$. Một tốc độ tăng theo nồng độ sẽ cho 5, vậy đường cong có uốn.
2. Tốc độ tỉ lệ với $S/(K + S)$. Vậy $\dfrac{1/(K + 1)}{0.2/(K + 0.2)} = 2.6$. Nhân ra: $K + 0.2 = 0.52\,(K + 1)$, nên $0.48 K = 0.32$ và $K = 0.67$.
3. Giả sử ở cả hai, lúc chìm mất 3 giây. Khi đó thời gian dành cho khí là 7 và 23 giây, và tỉ số là 3,3. Số này gần 5 hơn, nên đường cong uốn ít hơn và điểm nửa lớn hơn. Hai điểm không bao giờ thử được hình dạng của đường cong: một đường cong có hai con số khớp được với bất kì hai điểm nào.
:::

::: answer exr:f5-06-two-papers
1. Cặp số thứ nhất: \qty{22}{nmol/L}, 0,31, khoảng 7 phút. Cặp số thứ hai: \qty{5}{nmol/L}, 0,67, khoảng 23 giây. 2. Thời gian, vì nó khác nhau gần 20 lần.
:::

::: solution exr:f5-06-two-papers
1. Raths: $1.1 \times 10^{-3}/(4.9 \times 10^4) = 2.2 \times 10^{-8}$. Phần đầy là $10/(22.4 + 10) = 0.31$. Tốc độ là $4.9 \times 10^4 \times 10^{-8} + 0.0011 = 0.00159$ mỗi giây, và $0.693/0.00159 = 436$ giây. Yi: $10^{-2}/(2 \times 10^6) = 5 \times 10^{-9}$. Phần đầy là $10/(5 + 10) = 0.67$. Tốc độ là $0.02 + 0.01 = 0.03$ mỗi giây, và $0.693/0.03 = 23$ giây.
2. Phần đầy khác nhau khoảng 2 lần, còn thời gian khác nhau $436/23 = 19$ lần. Vậy hãy theo dõi liên kết theo thời gian ở \qty{10}{nmol/L}. Chủng nấm men, nhiệt độ và môi trường phải giống nhau trong cả hai phép thử, nếu không thì câu trả lời sẽ không chấm dứt được cuộc tranh cãi.
:::

::: answer exr:f5-06-line-of-rates
$k_\mathrm{on} = \qty{5e4}{L/(mol.s)}$, $k_\mathrm{off} = \qty{0.0010}{1/s}$, $K_\mathrm{d} = \qty{20}{nmol/L}$. Ở \qty{400}{nmol/L}, mô hình chờ đợi \qty{0.021}{1/s}. Tốc độ đo được thấp hơn nhiều, vậy ở đó có một bước chậm hơn quyết định nhịp độ.
:::

::: solution exr:f5-06-line-of-rates
Độ dốc là $(0.00300 - 0.00125)/(40 - 5) = 0.00005$ cho mỗi nmol/L và mỗi giây, tức là \qty{5e4}{L/(mol.s)}. Chân là $0.00125 - 5 \times 0.00005 = 0.00100$. Các điểm ở giữa cũng khớp: $0.001 + 20 \times 0.00005 = 0.002$. Tỉ số của chúng là $0.001/0.00005 = 20$. Ở \qty{400}{nmol/L}: $0.001 + 400 \times 0.00005 = 0.021$. Số đo được là 0,0060, chưa tới một phần ba của số ấy. Đường này nằm ngang dần, và một bước gắn vào duy nhất không làm được điều đó. Có lẽ protein đổi hình dạng sau khi gắn, hoặc có lẽ việc trộn quá chậm. Những điểm nằm giữa 40 và 400 sẽ cho thấy đường này rời hướng cũ ở đâu.
:::

::: answer exr:f5-06-wrong-guest
1. $D = E I/K_\mathrm{I}$. 2. $v = V_\mathrm{max} S/\big(K_\mathrm{M}(1 + I/K_\mathrm{I}) + S\big)$. 3. Điểm nửa tăng, còn tốc độ cao nhất giữ nguyên. Khi $S$ lớn, vị khách bị đẩy ra ngoài.
:::

::: solution exr:f5-06-wrong-guest
1. Khi cân bằng, $E I = K_\mathrm{I} D$, nên $D = E I/K_\mathrm{I}$.
2. Toàn bộ enzyme là $E_0 = E\,(1 + I/K_\mathrm{I}) + C$, nên $E = (E_0 - C)/(1 + I/K_\mathrm{I})$. Trạng thái tựa ổn định vẫn nói $E S = K_\mathrm{M} C$. Thay $E$ vào rồi nhân với dấu ngoặc: $(E_0 - C)\,S = K_\mathrm{M}(1 + I/K_\mathrm{I})\,C$. Đó là phương trình cũ với $K_\mathrm{M}(1 + I/K_\mathrm{I})$ ở chỗ của $K_\mathrm{M}$. Các bước khác không đổi.
3. Với $I = 0$, đường cong cũ trở lại. Với $I = K_\mathrm{I}$, điểm nửa lớn gấp đôi. Khi $S$ lớn hơn điểm nửa mới rất nhiều, $v$ gần bằng $V_\mathrm{max}$, dù có I hay không.
:::

::: answer exr:f5-06-crowded-flask
Khoảng 200 triệu tế bào trong một mililít.
:::

::: solution exr:f5-06-crowded-flask
Một phần mười của mùi là \qty{2.2}{nmol/L}. Đó là $2.2 \times 10^{-9} \times \const{N_A} = 1.3 \times 10^{15}$ phân tử trong một lít. Mỗi tế bào giữ 6 500 phân tử, nên có $1.3 \times 10^{15}/6500 = 2.0 \times 10^{11}$ tế bào trong một lít, tức $2 \times 10^8$ trong một mililít. Cách nhanh: mười triệu tế bào giữ một phần 200, và một phần mười thì nhiều gấp 20 lần. Vậy là 20 nhân mười triệu.
:::

::: answer exr:f5-06-fly-border
1. 2,41 lần. 2. Khoảng \qty{88}{µm}, tức 18 phần trăm của trứng. 3. Khoảng \qty{440}{µm}, gần hết cả quả trứng.
:::

::: solution exr:f5-06-fly-border
1. Theo @prop:f5-06-hill-81, số lần là $81^{1/5} = 2.41$.
2. Bicoid giảm chừng ấy lần trên quãng đường $d$ với $\mathrm{e}^{d/\lambda} = 81^{1/5}$. Lấy logarit: $d = \lambda \ln 81/5 = 100 \times 4.394/5 = 87.9$, tính bằng µm. Phần của trứng là $88/500 = 0.18$.
3. Với $n = 1$, đó là $100 \times 4.394 = 439$, tính bằng µm. Một cái chén đơn lẻ không thể vạch một đường biên trong quả trứng này.
:::

::: answer exr:f5-06-twenty-sites
Không phần nào đúng. Số mũ cho biết đường cong dốc chừng nào. Nó không đếm phân tử, và nó không nói gì về cùng một khoảnh khắc.
:::

::: solution exr:f5-06-twenty-sites
"Trong cùng một khoảnh khắc" là bức tranh mà trong đó mọi ligand nhảy lên cùng nhau. Không ai tin điều đó với 20 phân tử, và những cơ chế khác cũng cho đường cong dốc. "Đúng 20" cũng sai vì lí do ấy, và bản thân giá trị đo được có sai số của nó: $20.7 \pm 1.6$. Với những vị trí mà mỗi vị trí nhận một ligand, số mũ không thể lớn hơn số vị trí. Vậy dưới giả định ấy, người ta được phép nói rằng có ít nhất khoảng 20 vị trí tham gia. Người ta cũng được phép nói rằng đầu ra đi từ 10 tới 90 phần trăm khi tín hiệu tăng thêm khoảng một phần tư: $81^{1/20.7} = 1.24$.
:::

::: answer exr:f5-06-time-of-a-run
2. Sau 17,9 giây, và sau 48,0 giây. 3. Khi $S_0$ nhỏ: $S = S_0\,\mathrm{e}^{-V_\mathrm{max} t/K_\mathrm{M}}$. Khi $S_0$ lớn: $S = S_0 - V_\mathrm{max} t$, chừng nào $S$ còn lớn hơn $K_\mathrm{M}$ rất nhiều.
:::

::: hint exr:f5-06-time-of-a-run
Lật ngược phân số: $(K_\mathrm{M} + S)/S = K_\mathrm{M}/S + 1$. Bây giờ bạn cần tích phân của $1/S$ và tích phân của 1. Tích phân chạy từ $S_0$ xuống $S$, nên hãy coi chừng dấu. Với phần 2, thay $S = 15$ và $S = 3$. Hãy so thời gian thứ nhất với khung 3 của cái bình.
:::

::: answer exr:f5-06-round-corner
2. $y = 0.93$. 3. Quy tắc gần đúng cho $1 - 0.071 = 0.929$.
:::

::: hint exr:f5-06-round-corner
Khi tổng RuBP và số trung tâm bằng nhau thì RuBP tự do và trung tâm trống cũng bằng nhau: cả hai đều là $E_0(1 - y)$. Hãy đưa điều này vào hệ thức tự do nhân trống $= K_\mathrm{M}$ nhân số cặp. Với phần 3, $y$ gần bằng 1, nên chỉ ở vế trái hãy thay $y$ bằng 1, rồi lấy căn.
:::

::: answer exr:f5-06-tired-enzyme
Có hơn một kế hoạch tốt. Cốt lõi là: cho một đĩa ở trong peroxide đặc một lúc, đưa nó trở lại một nồng độ vừa phải, và so nó với một đĩa đã ở trong nước cũng chừng ấy thời gian.
:::

::: hint exr:f5-06-tired-enzyme
Một enzyme đã đầy lại khoẻ ngay khi peroxide loãng đi. Một enzyme bị hại thì không. Vậy hãy đo mọi đĩa trong *cùng* một ly, chẳng hạn ở 0,5 phần trăm, và chỉ thay đổi những gì chúng đã trải qua trước đó: 0, 10, 30 hay 60 giây ở 3 phần trăm. Hãy nghĩ xem một cái đĩa còn mang theo những gì khác: khí trong các sợi giấy và peroxide đặc. Một lần rửa trong nước, như nhau cho mọi đĩa, lo được cả hai. Hãy rút thăm thứ tự, lấy năm đĩa cho mỗi khoảng thời gian, và trước khi bắt đầu, viết ra bạn sẽ coi khác biệt nào là thật.
:::
