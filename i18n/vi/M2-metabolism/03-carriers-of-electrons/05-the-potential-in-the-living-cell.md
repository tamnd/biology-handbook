---
title: Thế trong tế bào sống
source: content/M2-metabolism/03-carriers-of-electrons/05-the-potential-in-the-living-cell.md
source_hash: "faff404c"
translator: agent:m2-ch03
reviewed_by: ""
---

Một cục pin gần cạn cho điện áp thấp hơn một cục pin mới, dù bên trong vẫn là những kim loại ấy. Một cặp trong tế bào cũng thế. Thế chuẩn tính cho lượng bằng nhau của dạng rỗng và dạng đầy. Nếu một tế bào giữ một dạng nhiều hơn hẳn dạng kia, lực kéo thay đổi.

@eq:m2-03-nernst nói thay đổi bao nhiêu. Với một cặp có hai electron, ở pH của giá trị chuẩn (trong công thức, *empty* là dạng rỗng và *full* là dạng đầy):

$$ E' = E'^{\circ} + \frac{RT}{2F} \ln \frac{[\text{empty}]}{[\text{full}]} $$ {#eq:m2-03-in-the-cell}

Nói bằng lời: càng nhiều dạng rỗng, lực kéo lên electron càng mạnh. Mỗi lần nhân mười của tỉ số đáng giá khoảng 0,03 vôn, tức 0,0296 ở 25 °C và 0,0309 ở 38 °C, nhiệt độ của một con chuột cống.

Vậy bạn cần một con số, tỉ số của $\mathrm{NAD^+}$ và NADH trong tế bào. Có được nó không dễ.

## Vì sao nghiền ra không giúp được

Nghiền một miếng gan trong acid, và toàn bộ NAD ra ngoài. Bạn đo được $\mathrm{NAD^+}$ và NADH trong thứ dịch ấy. Kết quả ít liên quan tới lực kéo mà một enzyme cảm thấy, vì hai lí do.

*Phần nhiều của nó bị giữ.* Thứ nằm trong túi của một protein không phải là chất tan, và nó không được tính trong @eq:m2-03-in-the-cell. Thứ dịch ấy cho thấy phần bị giữ và phần tự do gộp lại.

*Có hai căn phòng.* Một [[mitochondrion>|ty thể]] giữ NAD của riêng nó, và màng trong của nó không để NAD ra ngoài. Thứ dịch ấy trộn lẫn hai phòng.

Có một đường vòng qua cả hai trở ngại. Các nhà hoá sinh người Đức đề xuất nó vào những năm 1950, và Hans Krebs cùng các cộng sự ở Oxford đã thực hiện nó cho gan. Họ hoàn toàn không đo NAD.

## Hãy hỏi các bạn phản ứng

Lactate dehydrogenase nhanh, và có nhiều nó trong dịch tế bào gan. Giả sử nó nhanh đến mức phản ứng của nó luôn ở gần cân bằng. Khi đó @eq:m2-03-lactate buộc bốn chất vào nhau (*at pH 7* nghĩa là ở pH 7):

$$ K = \frac{[\text{pyruvate}]\,[\mathrm{NADH}]}{[\text{lactate}]\,[\mathrm{NAD^+}]} = 1.11 \times 10^{-4} \quad \text{at pH 7} $$ {#eq:m2-03-lactate-k}

Biết lactate và pyruvate, bạn suy ra tỉ số giữa $\mathrm{NAD^+}$ tự do và NADH tự do. Mà lactate và pyruvate thì dễ đo. Có nhiều chúng, và chỉ ít trong số đó dính vào protein (@fig:m2-03-lactate-gauge).

::: figure fig:m2-03-lactate-gauge {fig=m2-03-lactate-gauge width=1 alt="Bên trái: lactate và pyruvate, những chất đo được, nối qua một enzyme với NAD và NADH, những chất không đo được. Bên phải: một đồ thị chấm trên trục logarit cho tỉ số NAD tự do trên NADH trong gan chuột cống. Trong dịch tế bào: 725 khi no, 528 khi đói, 208 khi bị tiểu đường; trong ty thể: 8, 5 và 10."}
Một đồng hồ đo làm bằng enzyme. (a) Lactate và pyruvate nói lên thứ không nhìn thấy được, NAD và NADH tự do. (b) Tỉ số giữa NAD rỗng và NAD đầy trong gan chuột cống, trong dịch tế bào và trong ty thể. Mỗi khoảng của trục là một lần nhân mười. Số liệu từ [@williamson1967].
:::

::: evidence ev:m2-03-williamson (NAD của một lá gan rỗng đến đâu?)
*Câu hỏi.* Tỉ số giữa $\mathrm{NAD^+}$ tự do và NADH tự do trong gan của một con chuột cống sống là bao nhiêu, và nó có như nhau trong dịch tế bào và trong ty thể không?

*Phương pháp.* Derek Williamson, Patricia Lund và Hans Krebs làm đông gan chuột cống sớm nhất có thể sau khi chúng chết, bằng cách ép dẹt gan giữa hai khối kim loại lạnh hơn mọi thứ băng. Việc này chặn các enzyme lại. Họ đo các chất quanh ba enzyme dùng NAD: lactate dehydrogenase, làm việc trong dịch tế bào, và hai enzyme làm việc trong ty thể, cho 3-hydroxybutyrate và cho glutamate. Họ cũng đo lại các hằng số cân bằng trong điều kiện gần với điều kiện của tế bào, ở 38 °C và có muối [@williamson1967].

*Đối chứng.* Trong ty thể, hai enzyme khác nhau, với những bạn phản ứng khác nhau, phải cho cùng một tỉ số. Nếu một trong hai phản ứng ở xa cân bằng, rất có thể chúng đã không khớp nhau. Hai enzyme cho gần như cùng một tỉ số.

*Kết quả.* Trong dịch tế bào của chuột được ăn no, có 725 $\mathrm{NAD^+}$ tự do cho mỗi NADH tự do. Ở chuột bị bỏ đói, con số là 528, và ở chuột bị tiểu đường là 208. Trong ty thể, tỉ số vào khoảng 8, 5 và 10.

*Loại trừ.* Nó loại trừ một kho NAD chung cho cả tế bào. Nó cũng loại trừ việc lượng tổng trong dịch nghiền nói lên tỉ số tự do, vì NADH gắn vào protein nhiều hơn hẳn $\mathrm{NAD^+}$.

*Còn bỏ ngỏ.* Phương pháp dựa vào cân bằng. Một nhóm về sau cảnh báo rằng điều này phải được kiểm tra ở mỗi loại tế bào, và không phải lúc nào cũng đúng [@sun2012b].
:::

::: example ex:m2-03-potential-in-liver (Lực kéo của NAD trong một con chuột no)
*Dịch tế bào.* Tỉ số là 725, và $\ln 725 = 6.59$. Ở 38 °C, $RT/2F$ là 0,0134 vôn. Vậy $E' = -0.32 + 0.0134 \times 6.59 = -0.23$ vôn.

*Ty thể.* Tỉ số là 8, và $\ln 8 = 2.08$. Vậy $E' = -0.32 + 0.0134 \times 2.08 = -0.29$ vôn.

*So sánh.* Giá trị chuẩn là $-0.32$ vôn. Trong dịch tế bào, NAD kéo electron mạnh hơn thế, thêm 0,09 vôn. (Ta lấy giá trị chuẩn ở 25 °C, và pH 7 cho cả hai phòng. Cả hai đều là đơn giản hoá.)
:::

Bây giờ hãy giải câu đố của @sec:a-ladder-of-potentials. Làm sao lactate, ở $-0.19$ vôn, cho được electron cho NAD, ở $-0.32$? Trong một lá gan thật, NAD đứng ở khoảng $-0.23$. Lactate và pyruvate đứng ở cùng độ cao ấy, vì tế bào giữ nhiều lactate hơn pyruvate. Nhiều hơn bao nhiêu thì @eq:m2-03-lactate-k cho biết: $1/(725 \times 1.11 \times 10^{-4}) = 12$. Với mười hai lactate cho một pyruvate, hai cặp ngang nhau, và electron đi theo cả hai chiều dễ như nhau. Thêm một ít lactate từ một cơ đang làm việc, và chúng chảy sang NAD. Thêm một ít pyruvate, và chúng chảy ngược lại.

::: check chk:m2-03-starved-ratio
Ở một con chuột bị bỏ đói, tỉ số trong dịch tế bào là 528. Hãy tính có bao nhiêu lactate cho mỗi pyruvate. So với con chuột no, tỉ số này tăng hay giảm?
:::

## Một kho gần rỗng mà không bao giờ ngừng

Tỉ số 725 nghe như thể tế bào đã cạn NADH. Không phải. Hãy nghĩ tới một bến xe buýt nơi cứ mười giây lại có một chuyến rời đi. Ít người đứng đợi ở đó, vậy mà hàng nghìn người đi lại. Lượng có mặt ở một thời điểm không nói lên dòng chảy (Chương 1, Bản đồ chuyển hoá).

Phía rỗng còn có ích cho một việc khác. Những phản ứng phân giải thức ăn cần $\mathrm{NAD^+}$ làm bạn phản ứng, và với 725 phân tử ấy cho một NADH, cân bằng của các phản ứng này dịch về phía sản phẩm. Trong ty thể, nơi NADH trao electron cho chuỗi hô hấp, có nhiều dạng đầy hơn hẳn, và electron bắt đầu cú rơi từ chỗ cao hơn.

Vậy tế bào giữ NAD phần lớn rỗng. Nhưng có công việc cần một chất mang đầy. Cho việc đó, tế bào có một kho thứ hai.
