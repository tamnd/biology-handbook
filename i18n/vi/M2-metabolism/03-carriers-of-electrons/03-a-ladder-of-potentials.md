---
title: Cái thang của các thế
source: content/M2-metabolism/03-carriers-of-electrons/03-a-ladder-of-potentials.md
source_hash: "210b3231"
translator: agent:m2-ch03
reviewed_by: ""
---

Ở F2 bạn thả zinc vào copper sulfate màu xanh, và kim loại tan ra. Zinc giữ electron của nó kém chặt hơn copper, và [[electrochemical-series|dãy điện hoá]] đặt cả hai lên một thang tính bằng vôn. Thế càng cao, lực kéo lên electron càng mạnh. Oxygen đứng gần đỉnh, ở $+1.23$ vôn, và ion hydrogen ở 0.

Cũng thang ấy dùng được cho thức ăn. Lactate và pyruvate là một cặp, như zinc và ion của nó. NADH và $\mathrm{NAD^+}$ cũng vậy. Nhưng có một chỗ vướng. Bảng của F2 được lập cho nước có một mol $\mathrm{H^+}$ trong một lít, tức là pH 0. Một tế bào không sống được trong đó. Nước của nó có pH gần 7, ít proton hơn mười triệu lần.

## Dời điểm không tới pH 7

Proton tham gia vào nhiều nửa phản ứng. Khi đó ít proton hơn thì lực kéo thay đổi. Bao nhiêu? Hệ thức của F2 giữa năng lượng tự do và nồng độ cho câu trả lời.

::: derivation der:m2-03-ph-shift (pH làm gì với một thế) {lean="none: algebra with a measured relation of chemistry between free energy and concentration"}
Lấy một nửa phản ứng dùng $n$ electron và $h$ proton, còn mọi chất khác ở trạng thái chuẩn.

*Từ F2.* $\Delta G = \Delta G^\circ + RT \ln Q$, và $\Delta G = -nFE$. Chia cho $-nF$:

$$ E = E^\circ - \frac{RT}{nF} \ln Q $$ {#eq:m2-03-nernst}

*Các proton.* Chúng đứng về phía những chất bị dùng, vậy $Q = 1/[\mathrm{H^+}]^h$, và $\ln Q = h \times \mathrm{pH} \times \ln 10$.

*Ở 25 °C.* Thừa số $RT \ln 10/F$ là 0,0592 vôn. Vậy

$$ E = E^\circ - \qty{0.0592}{V} \times \frac{h}{n} \times \mathrm{pH} $$ {#eq:m2-03-ph-shift}
:::

Nói bằng lời: cứ mỗi bậc pH, một cặp nhận một proton cùng với mỗi electron mất 59 phần nghìn vôn.

::: example ex:m2-03-two-ends (Hai đầu của cái thang ở pH 7)
*Hydrogen.* $\mathrm{2H^+ + 2e^- \rightarrow H_2}$ có $h/n = 1$. Độ dời là $0.0592 \times 7 = 0.414$ vôn. Vậy thế đi từ 0 xuống $-0.41$ vôn. Bảng mà ta dùng dưới đây in $-0.42$.

*Oxygen.* $\mathrm{O_2 + 4H^+ + 4e^- \rightarrow 2H_2O}$ cũng có $h/n = 1$. Nó đi từ $1.23$ xuống cùng 0,41 vôn ấy, tới $+0.82$ vôn.

*Copper.* $\mathrm{Cu^{2+} + 2e^- \rightarrow Cu}$ không có proton. Nó ở nguyên tại $+0.34$ vôn.
:::

Hai đầu của cái thang cùng đi xuống, nên khoảng cách giữa chúng vẫn là 1,23 vôn. Một cặp có một proton cho hai electron, như NAD, đi xuống một nửa ngần ấy.

::: definition def:m2-03-standard-potential (Thế chuẩn sinh hoá) {lean="none: a term of chemistry, not a statement of mathematics"}
**Thế chuẩn sinh hoá** $E'^{\circ}$ của một cặp là thế điện cực của nó ở pH 7, khi mỗi chất tan khác ở một mol mỗi lít và mỗi chất khí ở áp suất một bar. Nếu ta không nói gì khác, nhiệt độ là 25 °C.
:::

Dấu phẩy nhỏ ở trên chỉ pH 7. Hãy để ý tới nó.

::: check chk:m2-03-shift-half
Một cặp nhận hai electron và một proton. Thế của nó ở pH 7 là $-0.32$ vôn. Ở pH 8 là bao nhiêu? Và ở pH 6?
:::

## Cái thang

@fig:m2-03-ladder là hình cần nhớ của chương này. Các khoảng cách đúng tỉ lệ.

::: figure fig:m2-03-ladder {fig=m2-03-ladder width=1 alt="Một thang đứng của các thế ở pH 7, đúng tỉ lệ. Từ trên xuống: hydrogen ở trừ 0,42 vôn, NAD và NADP ở trừ 0,32, pyruvate và lactate ở trừ 0,19, fumarate và succinate ở cộng 0,03, ubiquinone ở cộng 0,06, cytochrome c ở cộng 0,25, oxygen và nước ở cộng 0,82. Một thanh dài dành cho FAD trong các enzyme. Một mũi tên cho thấy electron rơi xuống."}
Cái thang của các thế ở pH 7 và 25 °C, mỗi chất khác ở trạng thái chuẩn, vẽ đúng tỉ lệ. Ta đặt thế thấp nhất ở trên cùng, nên electron rơi xuống. FAD có một thanh chứ không phải một vạch, vì thế của nó tuỳ vào enzyme giữ nó. Các giá trị lấy từ một giáo trình [@jakubowski].
:::

F2 vẽ những kẻ nhận mạnh ở trên cùng. Ở đây chúng nằm dưới cùng, để "xuống" với electron cũng là xuống trên trang giấy. Cả hai cách đều được dùng, và các con số như nhau.

| Cặp, rỗng và đầy | Số electron | $E'^{\circ}$ tính bằng vôn |
| --- | --- | --- |
| $\mathrm{H^+}$ và $\mathrm{H_2}$ | 2 | $-0.42$ |
| $\mathrm{NAD^+}$ và NADH | 2 | $-0.32$ |
| $\mathrm{NADP^+}$ và NADPH | 2 | $-0.32$ |
| pyruvate và lactate | 2 | $-0.19$ |
| fumarate và succinate | 2 | $+0.03$ |
| ubiquinone và dạng đầy của nó | 2 | $+0.06$ |
| cytochrome c với $\mathrm{Fe^{3+}}$ và với $\mathrm{Fe^{2+}}$ | 1 | $+0.25$ |
| oxygen và nước | 4 | $+0.82$ |

[[ubiquinone>|Ubiquinone]] và [[cytochrome>|cytochrome]] trong bảng là những chất mang ở phía sau, và Chương 7 nói chúng là gì. Đây là các giá trị của một giáo trình [@jakubowski]. Một cuốn sách khác có thể khác ở chữ số thập phân thứ hai, và với ubiquinone, chất nằm trong màng, thì khác nhiều hơn. Quy tắc đọc là quy tắc của F2 (@prin:f2-16-electron-flow): electron chảy từ thế thấp hơn tới thế cao hơn. Vậy NADH có thể trao electron cho mọi cặp ở dưới nó trong @fig:m2-03-ladder.

Bây giờ bạn thấy quy tắc kinh nghiệm của mục trước từ đâu mà có. Succinate đứng ở $+0.03$, xa bên dưới NAD. Electron của nó phải trèo 0,35 vôn mới tới được $\mathrm{NAD^+}$. Một flavin ở gần không thì nhận được chúng.

Nhưng khoan. Lactate đứng ở $-0.19$ còn NAD ở $-0.32$, phía trên nó. Vậy mà lactate vẫn cho electron của nó cho $\mathrm{NAD^+}$, trong gan bạn, ngay lúc này. Trên cái thang, đó là đi ngược dốc. Hãy giữ câu đố ấy. @sec:the-potential-in-the-living-cell giải nó.

## Làm sao ta biết các con số?

Nhúng một dây copper vào copper sulfate và một vôn kế chỉ ra một thế. Lactate và pyruvate không trao đổi electron với một sợi dây. Đường vòng là một enzyme và một cân bằng.

::: example ex:m2-03-two-roads (Hai con đường tới cùng một khoảng cách)
Trộn lactate, $\mathrm{NAD^+}$ và enzyme lactate dehydrogenase, rồi đợi đến khi không còn gì thay đổi. Bạn đo được NADH bằng ánh sáng 340 nanômét mà nó hấp thụ. Với @eq:m2-03-lactate ở pH 7, [[equilibrium-constant|hằng số cân bằng]] là $1.11 \times 10^{-4}$, ở 38 °C [@sun2012b; @williamson1967].

*Từ hằng số.* Khi cân bằng, hai cặp có cùng một thế, vậy $\Delta E'^{\circ} = (RT/2F) \ln K$. Ở 38 °C thừa số $RT/2F$ là 0,0134 vôn. $\ln(1.11 \times 10^{-4}) = -9.1$, và $0.0134 \times (-9.1) = -0.12$ vôn.

*Từ cái thang.* $-0.32 - (-0.19) = -0.13$ vôn.

Hai kết quả khớp nhau trong vòng một phần trăm vôn.
:::

Vậy ta có thể định vị một cặp so với một cặp khác bằng cách để một enzyme đưa chúng tới cân bằng. Một chuỗi các phép đo như thế kết thúc ở một cặp chịu nói chuyện với một sợi dây.

::: check chk:m2-03-read-the-ladder
Hãy dùng @fig:m2-03-ladder. Mọi chất ở trạng thái chuẩn, tại pH 7.

1. NADH có khử được fumarate không?
2. Cytochrome c dạng khử có khử được ubiquinone không?
3. Một thuốc nhuộm có $E'^{\circ}$ bằng $+0.01$ vôn. Những cặp nào trên cái thang có thể làm nó mất màu?
:::
