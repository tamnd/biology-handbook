---
title: Hai góc cho mỗi gốc
source: content/M1-proteins-and-enzymes/04-helices-sheets-and-turns/02-two-angles-for-each-residue.md
source_hash: "629d7432"
translator: agent:m1-ch04
reviewed_by: ""
---

Hãy lấy một cây thước gấp trong hộp đồ nghề. Nó gồm những đoạn cứng, và giữa hai đoạn là một bản lề. Chuỗi của một protein cũng có những đoạn cứng, đó là các tấm phẳng của mục trước. Nhưng ở mỗi khớp nó có hai bản lề chứ không phải một.

## Hai bản lề ở mỗi carbon alpha

Hai tấm phẳng gặp nhau ở một carbon alpha. Liên kết từ nitrogen đến carbon alpha là liên kết đơn, và liên kết từ carbon alpha đến carbon carbonyl kế tiếp cũng thế. Cả hai đều quay được. Không liên kết nào khác của khung quay dễ dàng. Vì thế hình dạng của cả bộ khung được quy định bởi hai góc cho mỗi gốc. @fig:m1-04-two-angles cho thấy chúng.

::: figure fig:m1-04-two-angles {fig=m1-04-two-angles width=1 alt="Trái: một đoạn chuỗi với hai tấm phẳng màu xám gặp nhau ở một carbon alpha. Một mũi tên tròn quay quanh liên kết từ nitrogen đến carbon alpha và được ghi là phi. Mũi tên kia quay quanh liên kết từ carbon alpha đến carbon kế tiếp và được ghi là psi. Một mạch bên, là một quả cầu xám, đứng trên carbon alpha. Phải: hai hình nhìn dọc theo liên kết từ nitrogen đến carbon alpha. Ở phi âm 60, mạch bên R nằm đối diện với carbon của tấm phẳng đứng trước. Ở phi dương 60, mạch bên R và carbon kế tiếp đều đứng gần carbon ấy."}
Hai bản lề của một gốc. Trái: hai tấm phẳng gặp nhau ở một carbon alpha mang mạch bên R. Phải: nhìn dọc bản lề thứ nhất, từ nitrogen đến carbon alpha. Chữ C ở trên là carbon của tấm phẳng đứng trước, và chữ C kia thuộc về tấm phẳng kế tiếp.
:::

::: definition def:m1-04-torsion-angle (Góc xoắn) {lean="none: a term of geometry with a rule of sign; the text gives the picture"}
Hãy nhìn dọc một liên kết từ nguyên tử phía trước đến nguyên tử phía sau. **Góc xoắn** của liên kết là góc từ nguyên tử kề của phía trước đến nguyên tử kề của phía sau. Nó dương khi bạn quay theo chiều kim đồng hồ và âm khi bạn quay ngược lại. Ở góc 0, hai nguyên tử kề che khuất nhau.
:::

Góc xoắn quanh liên kết từ N đến $\mathrm{C_\alpha}$ được gọi là $\phi$, chữ Hi Lạp phi. Góc xoắn quanh liên kết từ $\mathrm{C_\alpha}$ đến C được gọi là $\psi$, chữ psi. Góc thứ ba của khung, quanh liên kết peptide, luôn gần 180 độ và ta không cần nghĩ thêm về nó. Trong một chuỗi kéo dài hết cỡ, $\phi$ và $\psi$ đều bằng 180.

::: example ex:m1-04-count-the-angles (Bao nhiêu góc quy định hình dạng của GB1?)
GB1 có 56 gốc. Mỗi gốc có hai góc, như thế sẽ là $2 \times 56 = 112$. Nhưng gốc đầu tiên không có tấm phẳng nào đứng trước, nên $\phi$ của nó không có nghĩa. Gốc cuối cùng không có tấm phẳng nào đứng sau, nên $\psi$ của nó cũng không có nghĩa. Còn lại
$$ 2 \times 56 - 2 = 110 $$
góc.
:::

## Phần lớn các cặp góc không vừa

Bây giờ hãy quay bản lề thứ nhất và nhìn mạch bên. Ngoài nitrogen, có ba thứ đứng trên carbon alpha: mạch bên, một hydrogen và carbon carbonyl kế tiếp. Hydrogen thì nhỏ, hai thứ kia thì to. Trên nguyên tử phía trước, tức nitrogen, có một láng giềng to đứng lên: carbon của tấm phẳng đứng trước.

Ở $\phi = -60$, mạch bên chỉ ra xa carbon này, và hydrogen nhỏ nhận lấy phía chật. Như thế là đủ chỗ. Ở $\phi = +60$ thì ngược lại. Mạch bên và carbon kế tiếp đứng ở bên trái và bên phải carbon của tấm phẳng đứng trước, và cả ba đẩy nhau (@fig:m1-04-two-angles, phải).

Các amino acid của protein ở dạng L (Tập F3, Chương 5). Trong một chuỗi amino acid dạng D, mạch bên và hydrogen đổi chỗ cho nhau, và dấu cộng với dấu trừ cũng đổi theo. Vậy chiều tay của amino acid quyết định nửa nào của các góc được mở. Chúng ta sẽ cần điều này khi nói về chiều của xoắn.

Bản lề thứ hai có những chỗ chật riêng của nó. Một số cặp góc còn đưa oxygen của một tấm phẳng đến sát NH hoặc oxygen của tấm kế tiếp. G. N. Ramachandran, C. Ramakrishnan và V. Sasisekharan tính ra điều này năm 1963. Họ coi các nguyên tử là những quả cầu cứng, và với mỗi cặp góc họ hỏi có hai quả cầu nào chồng lên nhau không [@ramachandran1963]. Kết quả là một bản đồ với $\phi$ từ trái sang phải và $\psi$ từ dưới lên trên.

::: definition def:m1-04-ramachandran-plot (Đồ thị Ramachandran) {lean="none: a kind of graph, not a statement of mathematics"}
**Đồ thị Ramachandran** là bản đồ của một protein, trong đó mỗi gốc là một điểm, với góc $\phi$ theo chiều ngang và góc $\psi$ theo chiều đứng. Cả hai chạy từ $-180$ đến $180$ độ, và mép trái nối liền với mép phải.
:::

## Làm sao ta biết? Một bản đồ với vùng đất trống

Một phép tính với các quả cầu cứng là một lời tiên đoán. @fig:m1-04-ramachandran cho thấy phép đo cho ra điều gì.

::: figure fig:m1-04-ramachandran {fig=m1-04-ramachandran width=1 alt="Hai bản đồ hình vuông, phi từ âm 180 đến 180 độ theo chiều ngang và psi từ âm 180 đến 180 độ theo chiều đứng. Trái: 1 875 gốc không phải glycine cũng không phải proline. Phần lớn các chấm dồn vào hai ô ở nửa trái, một ô ghi là xoắn gần âm 63 và âm 41 và một ô ghi là sợi gần âm 119 và 138; nửa phải gần như trống. Phải: 187 glycine, với các chấm nằm trên cả hai nửa của bản đồ."}
Các góc của mười protein được đo rất chi tiết. (a) Mọi gốc trừ glycine và proline. Hai ô chứa 84 trong 100 gốc ấy. (b) Glycine, có một hydrogen ở chỗ của mạch bên. Mỗi chấm là một gốc. Các góc do chúng tôi tính, từ các toạ độ của Protein Data Bank.
:::

::: evidence ev:m1-04-room-decides (Có phải vì thiếu chỗ mà bản đồ trống?)
*Câu hỏi.* Có phải kích thước của các nguyên tử giữ các gốc ở ngoài phần lớn bản đồ?

*Phương pháp.* Các quả cầu cứng cho một bản đồ về những gì vừa chỗ. Độc lập với nó, các góc được đo trong những protein đã biết cấu trúc. Alice Zhou và cộng sự so sánh hai thứ cho khoảng 87 000 gốc của 850 protein [@zhou2011]. Cho chương này, chúng tôi đo mười protein của mục trước.

*Đối chứng.* Glycine có một hydrogen thứ hai ở chỗ các gốc khác có mạch bên. Nó nằm trong cùng những chuỗi ấy, trong cùng thứ nước ấy, với cùng những tấm phẳng ấy. Nếu mạch bên gây ra sự chật chội, glycine phải được tự do đi đến nơi các gốc khác không đến được.

*Kết quả.* Trong tập của chúng tôi, ô của xoắn chiếm 2,8 phần trăm bản đồ và ô của sợi chiếm 9,4 phần trăm. Mỗi ô chứa 786 trong 1 875 gốc, hai số bằng nhau là do tình cờ. Ở nửa phải, nơi $\phi$ dương, có 49 trong 1 875 gốc. Trong 187 glycine thì 111 nằm ở đó. Trong nghiên cứu lớn, chỉ cần các quả cầu cứng là đủ để có hình dạng của bản đồ.

*Loại trừ.* Một chuỗi nhận mọi góc dễ như nhau. Khi đó nửa phải sẽ chứa một nửa số chấm. Riêng các tấm phẳng cũng không đóng được nửa phải, vì glycine có cùng những tấm phẳng ấy.

*Còn bỏ ngỏ.* Sự thiếu chỗ nói một gốc không thể ở đâu. Còn vì sao các chấm dồn vào vài góc của vùng đất mở thì cần thêm liên kết hydrogen và nước để giải thích.
:::

Có hai gốc đứng riêng ra. Glycine tự do hơn mọi gốc khác. Proline ít tự do hơn, vì vòng của nó giữ chặt bản lề thứ nhất: trong tập của chúng tôi, $\phi$ của nó là $-66$ độ với độ lệch chuẩn 9. Cả hai sẽ trở lại ở mỗi chỗ uốn của chuỗi.

::: example ex:m1-04-read-the-map (Hai gốc của GB1 trên bản đồ)
Lysine 28 của GB1 có $\phi = -63$ và $\psi = -45$. Leucine 5 có $\phi = -118$ và $\psi = 126$. Chúng ở đâu trên bản đồ?

Lysine 28 nằm trong ô của xoắn, và leucine 5 nằm trong ô của sợi. Lysine 50 có $\phi = 56$ và $\psi = 37$. Nó ở nửa phải, trong đám chấm nhỏ của bản đồ bên trái. Vậy một gốc có mạch bên vẫn đứng được ở đó, nhưng hiếm.
:::

Bản đồ còn có một công dụng thứ hai. Người dựng mô hình của một protein từ ảnh tia X có thể đặt từng gốc lên bản đồ. Một mô hình có nhiều gốc trên vùng đất trống là một mô hình có lỗi, và những chỗ ấy là nơi cần xem lại trước tiên [@lovell2003].

::: check chk:m1-04-mirror-map
Một nhà hoá học tạo ra GB1 chỉ từ các amino acid dạng D. Hai ô đông đúc nằm ở đâu trên bản đồ của nó?
:::
