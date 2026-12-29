---
title: Khi bạn ghép khan hiếm
source: content/M1-proteins-and-enzymes/08-holding-on-to-a-partner/06-when-the-partner-is-scarce.md
source_hash: "43849453"
translator: agent:m1-ch08
reviewed_by: ""
---

Trước mặt bạn là một giá ống nghiệm nhỏ. Trong mỗi ống, bạn đã cho cùng một lượng nhỏ chất màu, và ngày càng nhiều một protein giữ chất màu ấy. Bạn biết mình đã cho vào cái gì, nhưng không biết cái gì còn tự do. Vậy mà công thức ở @sec:the-dissociation-constant lại hỏi về phần *tự do*.

Với oxygen và myoglobin, điều này không gây phiền gì. Chất khí ở trên dung dịch thay thế mỗi oxygen đã gắn. Trong một ống kín thì không có gì được thay thế. Cái gì protein lấy đi thì nước thiếu đi.

## Cái bạn cho vào không phải là cái còn tự do

Hãy nghĩ đến một trăm cái ghế và mười nghìn người khách. Những người đã ngồi xuống thì hầu như không ai thấy vắng. Bây giờ hãy nghĩ đến một trăm cái ghế và một trăm người khách. Nếu 60 người ngồi, chỉ còn 40 người đi lại.

Gọi $P_\mathrm{t}$ và $L_\mathrm{t}$ là các nồng độ toàn phần, tức là những gì bạn cho vào, và $x$ là nồng độ phức hợp. Mỗi phức hợp dùng hết một protein và một ligand. Vậy $P_\mathrm{t} - x$ protein còn tự do, và $L_\mathrm{t} - x$ ligand còn tự do. Định nghĩa khi ấy nói rằng $K_\mathrm{d}\,x = (P_\mathrm{t} - x)(L_\mathrm{t} - x)$. Nhân ra và chuyển tất cả về một vế:

$$ x^2 - (P_\mathrm{t} + L_\mathrm{t} + K_\mathrm{d})\,x + P_\mathrm{t} L_\mathrm{t} = 0. $$

Một phương trình như vậy có hai nghiệm, còn một ống nghiệm chỉ có một lượng phức hợp. Lượng phức hợp không thể nhỏ hơn không, và không thể nhiều hơn bạn ghép khan hiếm hơn trong hai bạn. Có phải trong khoảng ấy luôn có một nghiệm, và không bao giờ có hai?

::: proposition prop:m1-08-one-root (Một ống nghiệm, một câu trả lời)
Cho $P_\mathrm{t}$, $L_\mathrm{t}$ và $K_\mathrm{d}$ lớn hơn không. Khi ấy phương trình $x^2 - (P_\mathrm{t} + L_\mathrm{t} + K_\mathrm{d})\,x + P_\mathrm{t} L_\mathrm{t} = 0$ có đúng một nghiệm nằm giữa không và số nhỏ hơn trong hai số $P_\mathrm{t}$ và $L_\mathrm{t}$. Nghiệm ấy là
$$ x = \frac{(P_\mathrm{t} + L_\mathrm{t} + K_\mathrm{d}) - \sqrt{(P_\mathrm{t} + L_\mathrm{t} + K_\mathrm{d})^2 - 4 P_\mathrm{t} L_\mathrm{t}}}{2}. $$
:::

::: proof
Gọi vế trái là $f(x)$, lượng toàn phần nhỏ hơn là $m$ và lượng lớn hơn là $M$. Tại không, $f(0) = mM$, lớn hơn không. Tại $m$, $f(m) = m^2 - (m + M + K_\mathrm{d})\,m + mM = -K_\mathrm{d}\,m$, nhỏ hơn không. Đường cong của $f$ không có chỗ đứt, nên nó cắt mức không ở đâu đó giữa $0$ và $m$. Tích hai nghiệm của một phương trình như vậy là số hạng cuối của nó, $mM$. Nghiệm thứ nhất nhỏ hơn $m$, nên nghiệm thứ hai lớn hơn $M$, tức là nằm ngoài khoảng. Vậy có đúng một nghiệm ở trong. Đó là nghiệm nhỏ hơn trong hai nghiệm, tức nghiệm có dấu trừ trước căn.
:::

Nghiệm thứ hai đòi nhiều phức hợp hơn lượng có của cả hai bạn ghép. Nó là một con số do đại số làm ra mà không ống nghiệm nào chứa được.

## Công thức ngắn và công thức đúng

::: example ex:m1-08-five-and-five (Không tốt như vẻ ngoài)
Bạn trộn \qty{5}{µmol/L} protein với \qty{5}{µmol/L} ligand. Hằng số phân li là \qty{1}{µmol/L}. Bao nhiêu ligand được gắn?

*Công thức ngắn, lấy lượng toàn phần thế chỗ protein tự do.* $5/(5 + 1) = 0.83$.

*Phương trình đúng.* Tổng là $5 + 5 + 1 = 11$, và căn là $\sqrt{11^2 - 4 \times 5 \times 5} = 4.583$. Vậy $x = (11 - 4.583)/2 = 3.21$, và $3.21/5 = 0.64$ số ligand được gắn.

*Thử lại.* Mỗi bên còn tự do $5 - 3.21 = 1.79$, và $1.79 \times 1.79/3.21 = 1.0$, đúng như phải có.
:::

::: simulation sim:m1-08-bind (Một nửa được gắn ở đâu) {sim=bind}
Chương trình `bind` trộn một protein với ligand của nó và giải phương trình bậc hai chính xác cho phức hợp. Nó vẽ phần protein đã gắn cho ba lượng protein, bằng 0,01, 1 và 10 lần $K_\mathrm{d}$, rồi ghi các đường cong vào `sims/M1/bind/out/`. Các con số là tự đặt ra. Với $K_\mathrm{d} = 1$ µmol/L, một nửa protein được gắn khi tổng ligand là 1,005 µmol/L, 1,5 µmol/L và 6 µmol/L. Trong cả ba trường hợp, ligand tự do là 1 µmol/L. Ai đọc đường cong cuối như thể ligand không hề bị dùng bớt sẽ lấy 6 µmol/L làm $K_\mathrm{d}$ và sai 6 lần.

*Điều nó bỏ qua.* Hỗn hợp đã ở trạng thái cân bằng, và chương trình không nói phải chờ bao lâu mới tới đó. Mỗi protein có một chỗ gắn. Ligand không bám vào thành ống, mọi phân tử protein đều nguyên vẹn, và không điểm nào có sai số đo.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./M1/bind -protein 100 -ligand 60`. Phức hợp là 58,6 µmol/L, nên gần như mọi phân tử ligand đều được gắn. Sau đó hãy đổi `-kd` từ 1 thành 0,1 (trong lệnh thì viết dấu chấm, `-kd 0.1`), và xem phức hợp thay đổi ít thế nào. Điều này nói gì về một phép đo $K_\mathrm{d}$ với nhiều protein như vậy?
:::

Khi nào bạn được dùng công thức ngắn? Khi bạn ghép mà bạn theo dõi khan hiếm đến mức nó hầu như không lấy đi chút nào của bên kia. Một thói quen tốt là giữ nó ở một phần mười $K_\mathrm{d}$ hoặc ít hơn.

@fig:m1-08-scarce-partner cho thấy ba hàng ống nghiệm. Trong mỗi hàng, protein tăng dần còn ligand giữ ở một giá trị. Với một lượng vết ligand, bạn được đường cong quen thuộc, và điểm nửa của nó nằm ở $K_\mathrm{d}$. Với nhiều ligand hơn, đường cong dời sang phải, dù $K_\mathrm{d}$ giống nhau ở cả ba.

::: figure fig:m1-08-scarce-partner {fig=m1-08-scarce-partner width=1 alt="Tỉ phần ligand đã gắn, 0 đến 1, theo protein toàn phần, 0 đến 40 micromol trong một lít. Ba đường cong. Với 0,1 ligand, đường cong lên dốc, điểm nửa ở 1,05. Với 5 ligand, điểm nửa ở 3,5. Với 20, đường cong gần như thẳng cho đến 20 rồi ngả sang nằm ngang, điểm nửa ở 11."}
Một hằng số phân li, ba đường cong. Hằng số là \qty{1}{µmol/L}, và ligand toàn phần là 0,1, 5 hoặc \qty{20}{µmol/L}. Các chấm đánh dấu chỗ một nửa ligand được gắn. Các đường cong được tính từ phương trình đúng.
:::

## Điểm nửa dời đi, và bạn biết nó dời bao nhiêu

Ở điểm nửa, một nửa ligand được gắn và một nửa còn tự do, nên các cặp và ligand tự do có cùng nồng độ. Định nghĩa khi ấy nói rằng protein *tự do* bằng $K_\mathrm{d}$. Protein toàn phần là phần tự do cộng phần đã gắn:

$$ P_\mathrm{t}(\text{half}) = K_\mathrm{d} + \frac{L_\mathrm{t}}{2}. $$

Bằng lời: điểm nửa (chữ "half" trong công thức) nằm bên phải $K_\mathrm{d}$ một khoảng bằng nửa lượng ligand bạn cho vào. Trong hình, với đường cong ở giữa, đó là $1 + 5/2 = 3.5$.

Bây giờ giả sử một cặp có $K_\mathrm{d} = \qty{1}{nmol/L}$, và máy của bạn cần \qty{100}{nmol/L} ligand mới thấy được gì. Điểm nửa nằm ở $1 + 50 = 51$. Với một cặp giữ chặt hơn mười lần, nó nằm ở $0.1 + 50 = 50.1$. Một phép thử như vậy không đo hằng số. Nó đếm ligand.

Điều đó có thể đem ra dùng. Nếu ligand cao hơn $K_\mathrm{d}$ rất nhiều, mỗi protein bạn thêm vào đều bị bắt lấy, cho đến khi hết ligand. Đường cong là một đường thẳng có một góc gãy, và góc gãy nằm ở chỗ số túi hoạt động bằng số ligand. Vậy một nhà hoá sinh trước hết dùng nhiều ligand để biết bao nhiêu phần protein hoạt động, rồi dùng ít ligand để biết $K_\mathrm{d}$.

::: check chk:m1-08-chairs
Bạn dùng \qty{0.2}{nmol/L} một ligand đã đánh dấu và từ \qty{0}{nmol/L} đến \qty{500}{nmol/L} protein. Điểm nửa ở \qty{20}{nmol/L}. Bạn có cần phương trình đúng không?
:::

::: check chk:m1-08-shifted-half
Với \qty{10}{µmol/L} ligand, điểm nửa ở \qty{12}{µmol/L} protein toàn phần. $K_\mathrm{d}$ bằng bao nhiêu? Bạn sẽ làm gì để có một giá trị tốt hơn?
:::
