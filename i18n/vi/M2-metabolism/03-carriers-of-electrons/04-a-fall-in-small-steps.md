---
title: Rơi theo từng bước nhỏ
source: content/M2-metabolism/03-carriers-of-electrons/04-a-fall-in-small-steps.md
source_hash: "d7f23428"
translator: agent:m2-ch03
reviewed_by: ""
---

Từ NADH tới oxygen, cái thang đi xuống 1,14 vôn. Nghe thì ít. Hãy đổi nó sang đơn vị của thức ăn.

F2 đã cho chiếc cầu, $\Delta G = -nFE$. Nói bằng lời: năng lượng tự do là số electron, nhân với điện tích của một mol electron, nhân với số vôn. Điện tích của một mol electron là $\const{F}$. Với hai electron từ NADH tới oxygen:

$$ \Delta G'^{\circ} = -2 \times \const{F} \times \qty{1.14}{V} \approx \qty{-220}{kJ/mol} $$ {#eq:m2-03-nadh-oxygen}

Khi nước cắt ATP, khoảng 30 kilôjun mỗi mol được giải phóng trong điều kiện chuẩn (Chương 2, ATP chi trả cho công việc). Vậy một cặp electron trên đường từ NADH tới oxygen giải phóng gấp khoảng bảy lần ngần ấy. Năng lượng của thức ăn không nằm trong oxygen, và cũng không nằm riêng trong NADH. Nó nằm ở khoảng cách giữa hai bên.

::: check chk:m2-03-succinate-fall
Electron của succinate bắt đầu ở $+0.03$ vôn và rơi tới oxygen. Một cặp electron ấy giải phóng bao nhiêu kilôjun mỗi mol? Đó là phần nào của quãng rơi từ NADH?
:::

## Một cú rơi và nhiều bước

Hãy thả cả 220 kilôjun ra ở một nơi, như trong ngọn lửa, và bạn được nhiệt. Hãy để electron đi xuống từng bước, và ở một bước, một enzyme có thể làm gì đó với phần được giải phóng tại đấy.

::: example ex:m2-03-three-steps (Các bước cộng lại có đủ không?)
Với một cặp electron, $2F$ là 193 kilôjun cho mỗi vôn.

| Bước | Quãng rơi tính bằng vôn | Kilôjun mỗi mol |
| --- | --- | --- |
| NADH tới ubiquinone | $0.06 - (-0.32) = 0.38$ | 73 |
| ubiquinone tới cytochrome c | $0.25 - 0.06 = 0.19$ | 37 |
| cytochrome c tới oxygen | $0.82 - 0.25 = 0.57$ | 110 |
| tổng cộng | 1,14 | 220 |

Phải đủ thôi. Mỗi cặp ở giữa được tính một lần làm điểm cuối và một lần làm điểm đầu, rồi triệt tiêu. (Trong tế bào có nhiều hơn ba bước. Chương 7 có những bước còn lại.)
:::

Đây là định luật Hess mà bạn đã biết từ F2 (@fig:f2-10-glucose-paths). Một ngọn nến và một tế bào biến cùng một lượng đường và oxygen thành cùng một lượng carbon dioxide và nước thì có cùng một lượng năng lượng tự do để chi. Chúng khác nhau ở chỗ làm gì với nó dọc đường.

Tế bào cũng toả nhiệt. Khi Atwater và Benedict để người ở trong một buồng kín nhiều ngày và đo nhiệt, nó khớp với lượng thức ăn đã bị đốt [@atwater1903]. Các bước không tiết kiệm năng lượng. Chúng cho năng lượng một cơ hội đi qua ATP trước đã.

## Vì sao FAD thuộc về cặp của nó

NAD có một vạch trên cái thang, còn FAD có một thanh. Lí do nằm ở hàng cuối của bảng trong @sec:two-electrons-and-a-hydride. FAD làm việc bên trong một enzyme, và enzyme ấy cũng góp phần.

FAD bơi tự do trong nước đứng ở khoảng $-0.21$ vôn. Trong các enzyme, thế của một flavin đi từ $-0.47$ lên tới $+0.15$ vôn [@jakubowski]. Đó là một nửa của cả cái thang, cho cùng một phân tử nhỏ.

Làm sao một protein làm được điều đó? Nó giữ một trong hai dạng chặt hơn dạng kia. Nếu nó giữ $\mathrm{FADH_2}$ chặt hơn, dạng đầy được ưu tiên, FAD nhận electron dễ hơn, và thế tăng lên. Mỗi lần chặt hơn mười lần đáng giá một bậc cố định.

::: example ex:m2-03-grip-to-volts (Từ độ chặt tới vôn)
D-amino acid oxidase là một enzyme có FAD. Nó gắn FAD với [[dissociation-constant|hằng số phân li]] khoảng $10^{-7}$ mol mỗi lít, và gắn $\mathrm{FADH_2}$ với khoảng $10^{-14}$ [@jakubowski].

*Tỉ số.* Dạng đầy được giữ chặt hơn $10^{7}$ lần: bảy lần nhân mười.

*Bậc.* Với hai electron, một lần nhân mười là $0.0592/2 = 0.0296$ vôn.

*Độ dời.* $7 \times 0.0296 = 0.21$ vôn, đi lên.

*Kết quả.* $-0.21 + 0.21 = 0$ vôn. Giá trị trong giáo trình cho enzyme này là khoảng 0,0 vôn.
:::

Vậy một con số duy nhất cho "thế của FAD" không giúp được bạn. Thế thuộc về cặp gồm flavin và protein. Bằng cách giữ chặt hay lỏng, một tế bào đặt được cùng một chất mang lên nhiều nấc. Trong succinate dehydrogenase, flavin ở gần không, nơi electron của succinate với tới được.

::: check chk:m2-03-grip-down
Một enzyme thứ hai giữ FAD chặt hơn $\mathrm{FADH_2}$ một trăm lần. Tính theo vôn, flavin của nó ở trên hay ở dưới FAD tự do, và cách bao nhiêu?
:::

Mọi con số này có chung một điều kiện: mỗi chất ở một mol mỗi lít. Trong tế bào không có gì như thế.
