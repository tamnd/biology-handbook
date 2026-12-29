---
title: Khi lối tắt cho enzyme thất bại
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/05-when-the-enzyme-shortcut-fails.md
source_hash: "642b7233"
translator: agent:f5-ch06
reviewed_by: ""
---

Hãy giơ một chiếc lá xanh lên trước ánh sáng. Tế bào của nó đầy lục lạp, và lục lạp thì đầy một loại enzyme. Rubisco gắn carbon dioxide vào một loại đường có năm nguyên tử carbon, gọi tắt là RuBP. Trong chất dịch của một lục lạp có từ 2 tới \qty{5}{mmol/L} trung tâm hoạt động của nó [@lawlor2002; @caemmerer2020]. Vậy enzyme nhiều xấp xỉ bằng thứ đường mà nó xử lí. Lối tắt của ta được làm ra cho một cái bình chỉ có chút xíu enzyme. Trong một chiếc lá, nó có còn đúng không? Bạn cần một phép thử.

## Enzyme cắn mất bao nhiêu?

Lối tắt giữ $S$ đứng yên trong lúc enzyme được lấp đầy. Vậy việc lấp đầy phải lấy đi rất ít từ kho.

::: derivation der:f5-06-condition (Miếng cắn đầu tiên lớn chừng nào) {lean="none: an estimate of sizes that gives a condition, not a theorem with an error bound"}
Khi ở mức của nó, enzyme giữ $C = E_0 S_0/(K_\mathrm{M} + S_0)$ cơ chất. Hãy chia cho cả kho $S_0$. Phần của kho nằm trong các cặp là
$$ \varepsilon = \frac{C}{S_0} = \frac{E_0}{K_\mathrm{M} + S_0}. $$ {#eq:f5-06-epsilon}

*Bây giờ tới hai đồng hồ.* Khoảng cách khép lại với tốc độ $k_1 S_0 + k_{-1} + k_2$, tức là $k_1 (S_0 + K_\mathrm{M})$. Vậy thời gian nhanh là $t_\mathrm{fast} = 1/\big(k_1(S_0 + K_\mathrm{M})\big)$. Thời gian chậm là kho chia cho tốc độ ban đầu: $t_\mathrm{slow} = S_0/v = (K_\mathrm{M} + S_0)/(k_2 E_0)$. Chia thời gian nhanh cho thời gian chậm:
$$ \frac{t_\mathrm{fast}}{t_\mathrm{slow}} = \frac{k_2 E_0}{k_1 (K_\mathrm{M} + S_0)^2} = \frac{k_2/k_1}{K_\mathrm{M} + S_0} \times \varepsilon. $$

*So sánh.* Ta biết rằng $k_2/k_1$ nhiều nhất bằng $K_\mathrm{M}$. Vậy thừa số thứ nhất nhỏ hơn 1, và hai đồng hồ còn cách nhau xa hơn cả điều mà miếng cắn cho biết.
:::

Nếu $\varepsilon$ nhỏ hơn 1 rất nhiều thì miếng cắn đầu tiên nhỏ, hai đồng hồ cách nhau xa, và lối tắt đúng. Năm 1989, Lee Segel và Marshall Slemrod cho điều kiện này một hình thức toán học [@segel1989]. Ngay cả khi có ít cơ chất, lối tắt vẫn dùng được nếu $E_0$ nhỏ so với $K_\mathrm{M}$.

Hãy thử hai cái bình của @fig:f5-06-phase-path, cả hai đều có cơ chất 30 và $K_\mathrm{M}$ bằng 30.

| | Ít enzyme | Nhiều enzyme |
| --- | ---: | ---: |
| $E_0$ (µmol/L) | 0,2 | 30 |
| $\varepsilon = E_0/(30 + 30)$ | 0,003 | 0,5 |
| Thời điểm xem | 10 s | 0,1 s |
| Sản phẩm, mô hình đầy đủ (µmol/L) | 9,10 | 9,5 |
| Sản phẩm, lối tắt (µmol/L) | 9,12 | 13,0 |

Ở bình thứ nhất, lối tắt sai 2 phần nghìn; ở bình thứ hai, nó sai hơn một phần ba. Lối tắt tin rằng cả 30 cơ chất đều tự do trong nước. Thật ra, trong phần lớn thời gian ấy, khoảng một phần ba của chúng nằm trong enzyme.

## Chiếc lá

Bây giờ tới rubisco. $K_\mathrm{M}$ của nó với RuBP tự do vào khoảng \qty{0.02}{mmol/L} [@lawlor2002]. Lấy \qty{4}{mmol/L} trung tâm và tới \qty{8}{mmol/L} RuBP. Khi đó $\varepsilon = 4/(0.02 + 8) = 0.50$. Số này không nhỏ. Không được dùng công thức Michaelis-Menten với RuBP *tổng cộng*. Với RuBP *tự do* thì công thức vẫn đúng. Nhưng thứ mà một nhà hoá học đo được trong chiếc lá nghiền nát không phải là lượng tự do.

::: derivation der:f5-06-half-of-total (Ở đâu thì một nửa số trung tâm đầy?) {lean="none: two lines of algebra at one point of the curve"}
Ở điểm nửa, RuBP tự do bằng $K_\mathrm{M}$. RuBP đã gắn bằng một nửa số trung tâm, $E_0/2$. Lượng tổng cộng $S_\mathrm{T}$ là tổng của hai phần:
$$ S_\mathrm{T} = K_\mathrm{M} + \frac{E_0}{2}. $$ {#eq:f5-06-half-total}
:::

Với các con số của chiếc lá, đó là $0.02 + 4/2 = 2.02$, tính bằng mmol/L. Công thức đơn giản thì đặt điểm nửa ở 0,02, thấp hơn một trăm lần. Hình dạng đường cong cũng khác (@fig:f5-06-leaf). Mỗi RuBP mới tìm được ngay một trung tâm trống, nên đường vẽ đi thẳng lên cho tới khi các trung tâm đầy. Rồi nó ngoặt gấp, ở khoảng một RuBP cho mỗi trung tâm.

::: figure fig:f5-06-leaf {fig=f5-06-leaf width=1 alt="Bên trái: một tế bào lá với những lục lạp xanh, một lục lạp được phóng to với nhiều trung tâm hình tròn, gần như cái nào cũng có một chấm bên trong. Bên phải: phần trung tâm đã đầy theo tổng RuBP cho mỗi trung tâm, từ 0 tới 5. Một đường liền đi thẳng lên, ngoặt ở gần 1 rồi nằm ngang. Một đường đứt nét gần bằng 1 ngay từ đầu. Các dấu: dưới 2, chậm hơn; từ 4 tới 5, cây bình thường."}
Rubisco trong lục lạp của nó. Bên trái: hình vẽ, không theo tỉ lệ. Bên phải: phần trung tâm đầy, do tính toán. Đường liền: có tính cả RuBP đã gắn. Đường đứt nét: công thức đơn giản, bị dùng sai với lượng tổng cộng. Các dấu lấy từ cây thuốc lá [@price1995].
:::

::: evidence ev:f5-06-tobacco (Chiếc lá theo lượng đường tự do hay lượng đường tổng cộng?)
*Câu hỏi.* RuBP của một chiếc lá có thể giảm tới đâu trước khi lá thu ít carbon dioxide hơn?

*Phương pháp.* G. Dean Price và các đồng sự tạo ra những cây thuốc lá có ít hơn một enzyme giúp làm lại RuBP. Ở mỗi cây, họ đo RuBP và lượng carbon dioxide mà lá thu vào [@price1995].

*Đối chứng.* Những cây chị em từ cùng lứa hạt, có hoạt tính bình thường.

*Kết quả.* Lá bình thường có từ 4 tới 5 phân tử RuBP cho mỗi trung tâm của rubisco. Lượng thu vào chỉ giảm khi RuBP đã xuống còn 30 tới 40 phần trăm mức bình thường, tức dưới 2 cho mỗi trung tâm.

*Loại trừ.* Công thức đơn giản với RuBP tổng cộng. Theo nó, lá phải giữ được chín phần mười tốc độ cho tới tận \qty{0.18}{mmol/L} đường.

*Còn bỏ ngỏ.* Mô hình của ta ngoặt ở 1 cho mỗi trung tâm, còn các cây thì bắt đầu chậm lại khi dưới 2. Một bài tổng quan đặt chỗ ngoặt ở 1 tới 1,5 [@lawlor2002]. Có thể một phần lục lạp nhận ít ánh sáng hơn, và có những phân tử khác nằm ở một số trung tâm. Các con số không cho biết lí do nào mới là lí do thật.
:::

## Chuyện này có hay xảy ra không?

Kathy Albe và các đồng sự so 140 cặp gồm một phân tử và các trung tâm của enzyme của nó, ở nhiều sinh vật. Trong 88 phần trăm số cặp, phân tử ấy ít nhất cũng nhiều bằng số trung tâm [@albe1990]. Vậy trong tế bào, lối tắt thường đúng, nhưng không phải ở đâu cũng đúng. Khi nó thất bại, hãy lấy lượng tổng cộng, tự do cộng đã gắn, làm biến chậm, như ta đã làm với chiếc lá.

::: check chk:f5-06-epsilon-by-hand
Một enzyme có \qty{1}{µmol/L} trung tâm và $K_\mathrm{M}$ bằng \qty{50}{µmol/L}. Chỉ có \qty{0.5}{µmol/L} cơ chất, ít hơn cả enzyme. Bạn có được dùng lối tắt không?
:::
