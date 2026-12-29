---
title: Hai electron và một hydride
source: content/M2-metabolism/03-carriers-of-electrons/02-two-electrons-and-a-hydride.md
source_hash: "83d00c94"
translator: agent:m2-ch03
reviewed_by: ""
---

Cơ của bạn tạo ra lactate khi bạn chạy nhanh, và gan biến nó trở lại. Bước đầu tiên trên đường trở lại lấy hai hydrogen ra khỏi carbon ở giữa của lactate. Carbon ấy có một nhóm OH và một hydrogen trước bước này, và một liên kết đôi với oxygen sau bước này. Theo cách đếm của mục trước, nó cho được 4 electron lúc trước, và bây giờ nó cho được 2.

Hai electron đã đi mất. Không có oxygen nào ở đó. Hãy xem trong phương trình còn có gì:

$$ \text{lactate} + \mathrm{NAD^+} \rightleftharpoons \text{pyruvate} + \mathrm{NADH} + \mathrm{H^+} $$ {#eq:m2-03-lactate}

$\mathrm{NAD^+}$ đã nhận chúng. Bạn đã gặp nó ở F3 và M1: [[nad|nicotinamide adenine dinucleotide]], một phân tử nhỏ đi từ enzyme này sang enzyme khác.

::: definition def:m2-03-electron-carrier (Chất mang electron) {lean="none: a term of biochemistry, not a statement of mathematics"}
Một **chất mang electron** là một phân tử nhận electron trong một phản ứng và cho chúng đi trong một phản ứng khác, rồi trở lại như trước. Dạng giữ các electron gọi là dạng khử, và dạng không có chúng gọi là dạng oxi hoá.
:::

Một lời về tên gọi, cho chương này và cho cả tập. NAD chỉ cả cặp, hoặc chỉ dạng rỗng của nó, $\mathrm{NAD^+}$. NADH luôn là dạng đầy, có thêm hai electron. Dấu cộng nói về một điện tích trên vòng. Cả phân tử có hai phosphate mang điện âm, nên $\mathrm{NAD^+}$ xét toàn bộ không phải là một ion dương.

## Một carbon thay đổi

NAD là một phân tử lớn: dạng đầy của nó có khối lượng mol 665 gam mỗi mol. Nó được dựng từ hai nucleotide, những đơn vị cũng dựng nên RNA, nối với nhau ở các phosphate. Một trong hai có base là adenine, còn cái kia có một vòng tên là nicotinamide. Chỉ vòng nicotinamide làm việc, và trong vòng này chỉ một carbon (@fig:m2-03-nad-ring). Đó là carbon 4, đối diện thẳng với nitrogen.

::: figure fig:m2-03-nad-ring {fig=m2-03-nad-ring width=1 alt="Hai vòng sáu nguyên tử có một nitrogen ở dưới cùng, nối nhau bằng một cặp mũi tên. Bên trái, dạng rỗng: vòng có ba liên kết đôi, một dấu cộng trên nitrogen, và một hydrogen trên carbon 4 ở trên cùng. Bên phải, dạng đầy: carbon 4, được đánh dấu, có hai hydrogen, một cái màu đỏ; vòng có hai liên kết đôi và dấu cộng đã mất. Hydrogen màu đỏ đến từ một phân tử lactate trên mũi tên."}
Vòng của NAD, rỗng và đầy. Carbon 4 được đánh dấu. Hydrogen màu đỏ đến từ lactate cùng cả hai electron của liên kết: một hydride. R là phần còn lại của phân tử.
:::

Một nguyên tử hydrogen có một electron. Hydrogen chuyển đi ở đây mang theo cả hai electron của liên kết, nên nó là một hydride, $\mathrm{H^-}$. F3 đi theo các mũi tên của phép [[hydride-transfer|chuyển hydride]] này. Để đếm thì một dòng là đủ: một hydride là một proton và hai electron. Nó đậu xuống carbon 4, và hai electron bù cho nitrogen mang điện dương.

Hydrogen thứ hai của lactate, cái ở nhóm OH, rời đi thành một proton. Nó đi vào nước. Đó là $\mathrm{H^+}$ ở cuối @eq:m2-03-lactate, và vì nó mà pH sẽ quan trọng ở mục sau.

::: check chk:m2-03-where-from
Trong @fig:m2-03-nad-ring, vòng được thêm bao nhiêu electron và bao nhiêu proton? Vì sao dấu cộng trên nitrogen biến mất?
:::

## Chất mang kia ở nhà

Bây giờ hãy lấy một mẩu thức ăn khác. Succinate, một acid nhỏ có bốn carbon, có hai nhóm $\mathrm{CH_2}$ cạnh nhau. Tế bào lấy của mỗi nhóm một hydrogen, và để lại một liên kết đôi giữa hai carbon. Nhưng lần này $\mathrm{NAD^+}$ không nhận chúng. Một [[flavin]] nhận: flavin adenine dinucleotide, FAD. Nó thành $\mathrm{FADH_2}$.

Sau hai ví dụ này có một quy tắc kinh nghiệm. Khi hai hydrogen đến từ một carbon và oxygen của nó, như ở lactate hay ở ethanol, kẻ nhận thường là $\mathrm{NAD^+}$. Khi chúng đến từ hai carbon cạnh nhau, như ở succinate hay ở một acid béo, kẻ nhận thường là FAD. Quy tắc có ngoại lệ, và hai mục sau cho biết lí do của nó.

| | NAD | FAD |
| --- | --- | --- |
| nhận | một hydride; một proton đi vào nước | hai hydrogen, tức là hai electron và hai proton |
| cho electron | hai cái một lúc | hai cái một lúc hoặc từng cái một |
| dạng đầy | $\mathrm{NADH + H^+}$ | $\mathrm{FADH_2}$ |
| chỗ ở | đi từ enzyme này sang enzyme khác | ở lại trong enzyme của nó |

Hàng cuối cùng quan trọng nhất. NAD là một [[coenzyme]] đến rồi đi. FAD là một [[prosthetic-group|nhóm ngoại]]: nó được giữ chặt đến mức không rời đi giữa hai vòng, và trong một số enzyme, một liên kết gắn nó vĩnh viễn. Vậy $\mathrm{FADH_2}$ không trôi qua tế bào cùng các electron của nó. Chất mang tiếp theo phải đến tận enzyme mà lấy.

Hàng thứ hai cũng có ích. Nhiều chất mang ở phía sau giữ một ion sắt, và sắt nhận từng electron một. Một flavin có thể nhận hai electron từ thức ăn rồi cho ra từng cái một, như F3 đã cho thấy.

::: check chk:m2-03-which-carrier
Bạn chờ đợi chất mang nào cho mỗi bước?

1. Ethanol thành acetaldehyde.
2. Một chuỗi có $-\mathrm{CH_2{-}CH_2}-$ thành một chuỗi có $-\mathrm{CH{=}CH}-$.
3. Malate, chất có một carbon mang một H và một OH, thành oxaloacetate, chất có một liên kết đôi với oxygen ở đó.
:::

## Làm sao ta biết chất mang đi vòng quanh?

M1 đã kể hydrogen nặng, gắn trên ethanol, được tìm lại trên NADH rồi trên lactate như thế nào [@fisher1953; @simoni2004]. Vậy hydrogen chuyển sang nguyên một khối. Còn việc chất mang phải quay về, bạn tự tính ra được.

::: estimate est:m2-03-nadh-per-day (Bạn cần bao nhiêu NAD, nếu nó chỉ làm việc một lần?)
*Oxygen.* Người đang nghỉ ở @est:m2-03-candle-person lấy 7,5 milimol trong một phút. Một ngày có 1 440 phút, vậy đây là 10,8 mol trong một ngày.

*Electron.* Mỗi phân tử oxygen nhận 4, vậy là 43 mol electron, hay 21,6 mol cặp electron.

*Chất mang.* Giả sử mỗi cặp đi trên NAD một lần. (Một số đi trên FAD, nên con số này hơi cao.) Với 665 gam mỗi mol, 21,6 mol có khối lượng 14 kilôgam.

Không ai mang 14 kilôgam chất ấy trong người, và cũng không ai ăn ngần ấy. Cơ thể có một lượng nhỏ, và mỗi phân tử làm việc nhiều lần trong một ngày.
:::

Một chất mang rỗng không phải là đã dùng hết. Nó đang sẵn sàng. Nhưng nếu không có gì lấy electron khỏi NADH, chẳng mấy chốc mọi chất mang đều đầy, và những phản ứng cần một chất mang rỗng ngừng lại. Chương 5, Khi thiếu oxygen, trở lại với điều này. Trong bạn, phần lớn các chất mang đầy trút electron vào oxygen, nhờ các chất mang của Chương 7, Chuỗi hô hấp.

Điều gì làm electron đi theo chiều ấy, từ thức ăn tới NAD và từ NAD tới oxygen, chứ không đi ngược lại? Để trả lời, bạn cần một cái thang đo.
