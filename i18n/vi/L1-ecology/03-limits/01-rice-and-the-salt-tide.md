---
title: Cây lúa và con nước mặn
source: content/L1-ecology/03-limits/01-rice-and-the-salt-tide.md
source_hash: "d607eb56"
translator: agent:l1-ch03
reviewed_by: ""
---

Bến Tre, một tỉnh cho đến năm 2025, nằm giữa những nhánh cuối cùng của sông Mekong, một phía giáp biển. Trong một năm bình thường, con sông đẩy lùi nước biển. Đầu năm 2016 sông quá yếu để đẩy, và khoảng 31 trong mỗi 100 hecta lúa của tỉnh bị hư hại hoặc mất trắng [@thach2023].

Một ruộng lúa trong nước hơi mặn trông gần như bình thường. Thêm một ít muối, lúa đứng thưa hơn và mang ít hạt hơn. Thêm nữa thì không còn gì để gặt. Ở đâu đó trên đường đi có một giới hạn, và muốn tìm nó bạn cần một con số cho muối.

## Một con số cho muối

Nước tinh khiết hầu như không dẫn điện. Muối tan trong nước gồm các ion, mà ion mang điện tích, nên nước mặn dẫn điện tốt. Vì thế người làm việc ngoài đồng nhúng một đầu dò nhỏ vào nước và đọc độ dẫn điện, tính bằng decisiemens trên mét, dS/m.

| Nước | Độ dẫn điện |
| --- | --- |
| Nước sạch của một trại lúa ở California [@grattan2002] | 0,4 dS/m |
| Nước sông mà ở mức ấy nông dân đồng bằng bắt đầu lo, khoảng 2,6 g muối trong một lít [@thach2023] | 4 dS/m |
| Nước biển bình thường, khoảng 35 g muối trong một kilôgam [@boyd2002] | 50 dS/m |

## Một thửa ruộng với những vòng kim loại

::: evidence ev:l1-03-rice-rings (Một ruộng lúa chịu được bao nhiêu muối?)
*Câu hỏi.* Từ độ mặn nào trở đi cây lúa cho ít hạt hơn, và năng suất giảm nhanh đến đâu?

*Phương pháp.* Stephen Grattan và cộng sự đặt những vòng kim loại, giống như những cái chậu không đáy, vào một ruộng lúa ngập nước ở California. Năm 1996 và một lần nữa năm 1997, mỗi vòng nhận nước có một trong bảy độ mặn, từ 0,4 đến 10 dS/m, suốt cả vụ. Cuối vụ họ cân hạt [@grattan2002].

*Đối chứng.* Một số vòng trên cùng thửa ruộng nhận chính nước của trại, 0,4 dS/m. Mỗi độ mặn có ba hoặc bốn vòng, xếp ngẫu nhiên theo khối, để một góc ruộng tốt hơn không thể làm lợi cho riêng một nghiệm thức.

*Kết quả.* Đến 1,9 dS/m, năng suất gần như không đổi. Trên mức này, cứ thêm 1 dS/m thì năng suất giảm một lượng bằng 9,1 phần trăm của năng suất cao nhất. Ở 7,4 dS/m, một nửa số hạt đã mất.

*Loại trừ.* Phần mất đi không phải do một năm khô hạn hay do đất, vì các vòng đối chứng đứng trên cùng thửa ruộng, dưới cùng một bầu trời.

*Còn bỏ ngỏ.* Đây là một nơi và hai giống lúa. Những giống khác và những hỗn hợp muối khác có thể làm các con số dịch đi. Một chỉ dẫn cũ hơn, phần lớn dựa trên việc làm trong phòng thí nghiệm, đã đặt điểm bắt đầu mất mát ở 3,0 dS/m.
:::

Kết quả có hai phần: một đoạn nằm ngang và một đường đi xuống. Hãy tự điền bảng bằng tay. Bắt đầu từ 100 phần trăm, và bớt đi 9,1 cho mỗi bậc 1 dS/m trên mức 1,9.

| Độ mặn (dS/m) | Số bậc trên 1,9 | Năng suất, phần trăm của mức cao nhất |
| --- | --- | --- |
| 1,0 | 0 | 100 |
| 1,9 | 0 | 100 |
| 2,9 | 1 | 90,9 |
| 3,9 | 2 | 81,8 |
| 4,9 | 3 | 72,7 |

Hãy viết $C$ cho số dS/m và $Y$ cho năng suất tính bằng phần trăm của mức cao nhất. Trên mức 1,9, bảng chính là đường thẳng

$$ Y = 100 - 9.1\,(C - 1.9). $$ {#eq:l1-03-rice-line}

Hãy thử ở một đầu: với $C = 1.9$, dấu ngoặc bằng không, và bạn trở về đoạn nằm ngang. @fig:l1-03-rice-yield cho thấy cả hai phần.

::: figure fig:l1-03-rice-yield {fig=l1-03-rice-yield width=0.92 alt="Một đồ thị đường. Trục ngang: độ mặn của nước ruộng từ 0 đến 14 decisiemens trên mét. Trục đứng: năng suất hạt tính bằng phần trăm của mức cao nhất, từ 0 đến 100. Đường nằm ngang ở 100 cho đến 1,9, rồi đi xuống thẳng. Một chấm đánh dấu 50 phần trăm ở 7,4. Đường vẽ liền đến 10 và vẽ đứt nét từ đó đến số không ở 12,9. Hai vạch nhỏ dưới đường ở 0,4 và 10 đánh dấu độ mặn thấp nhất và cao nhất đã được thử. Một dòng chữ nói rằng nước biển ở mức 50, xa về bên phải."}
Năng suất lúa theo lượng muối trong nước, dưới dạng đường được khớp với thí nghiệm ngoài ruộng năm 1996 và 1997 [@grattan2002]. Phần đứt nét là do chúng tôi kéo dài qua những độ mặn đã được thử. Nước biển, ở 50 dS/m, sẽ nằm cách gần bốn lần bề rộng của đồ thị này về bên phải.
:::

::: example ex:l1-03-rice-loss (Đọc đường thẳng cho đồng bằng)
Hãy lấy nước 4 dS/m, mức mà nông dân bắt đầu lo. Nếu đường của thửa ruộng ở California cũng đúng cho một ruộng ở đồng bằng, năng suất sẽ là $100 - 9.1 \times (4 - 1.9) = 80.9$ phần trăm của mức cao nhất, tức là khoảng một phần năm số hạt sẽ mất.

Đường ấy chạm số không ở đâu? Nó phải giảm 100 phần trăm, tức là $100/9.1 = 11$ bậc 1 dS/m, nên nó gặp số không ở khoảng $1.9 + 11 = 12.9$ dS/m. So với nước biển, đó là $12.9/50 = 0.26$, khoảng một phần tư lượng muối của biển. Đây là một phỏng đoán thô, vì các phép thử dừng ở 10 dS/m và các giống lúa của đồng bằng thì khác.
:::

## Một cây, ba giới hạn

Các vòng kim loại còn cho thấy một điều khác. Trong nước 3,0 dS/m, một phần ba số cây non đã vắng mặt sau bốn tuần. Một cây đã trổ bông chịu nước ấy tốt hơn, ít nhất trong một thời gian ngắn [@grattan2002]. Vậy một giới hạn thuộc về một giai đoạn của cuộc đời. Giới hạn có ý nghĩa với cả loài là cánh cổng hẹp nhất trên con đường từ hạt đến hạt.

Bây giờ hãy ghép các mảnh lại. Với mỗi điều kiện, như muối hay nhiệt độ, một sinh vật có những giá trị mà ở đó nó sống tốt, những giá trị mà ở đó nó chỉ cầm cự, và những giá trị mà ở đó nó chết. @fig:l1-03-tolerance vẽ điều này thành ba dải, dải này nằm trong dải kia.

::: figure fig:l1-03-tolerance {fig=l1-03-tolerance width=0.92 alt="Một đường cong hình quả đồi trên một trục đi từ ít đến nhiều của một điều kiện. Dưới đường cong là ba thanh ngang, thanh này dưới thanh kia. Thanh ngắn nhất ghi sinh sản, thanh dài hơn ghi sinh trưởng, và thanh dài nhất ghi còn sống. Cả ba nằm cân giữa dưới đỉnh đồi. Bên trái và bên phải thanh dài nhất là chữ chết."}
Một giới hạn sinh thái, vẽ không có con số. Đường cong cho thấy sinh vật sống tốt đến đâu. Một sinh vật có thể còn sống trong những điều kiện mà nó không lớn thêm nữa, và lớn lên ở nơi mà nó không còn sinh sản. Một loài chỉ giữ được một nơi qua các thế hệ ở chỗ mà nó sinh sản.
:::

::: definition def:l1-03-tolerance (Giới hạn sinh thái) {lean="none: a term of biology, not a statement of mathematics"}
**Giới hạn sinh thái** của một sinh vật đối với một điều kiện là tập hợp các giá trị của điều kiện ấy mà ở đó nó sống được, trong khi các điều kiện khác giữ như đã nêu.
:::

Phần cuối của định nghĩa có ý nghĩa. Một cây được tưới đủ nước có thể chịu được cái nóng sẽ giết nó khi đất khô.

Một số sinh vật có giới hạn rộng đối với điều kiện này và giới hạn hẹp đối với điều kiện khác. Mô chịu được muối thì phải được xây và được nuôi, và những gì dùng vào đó không thể đi vào hạt. Bạn biết điều này từ Tập E1 với tên [[evolutionary-trade-off|đánh đổi tiến hoá]]. Cây ngập mặn ở phần sau cho thấy cái giá ấy.

::: check chk:l1-03-harvest-at-six
Hãy dùng @eq:l1-03-rice-line. Bạn chờ đợi năng suất nào trong nước 5,9 dS/m? Phần nào của câu trả lời đến từ thửa ruộng, và phần nào bạn ít tin hơn nếu áp dụng cho một trại ở nước khác?
:::

::: check chk:l1-03-alive-is-not-enough
Một người làm vườn ở một nước lạnh có cây xoài đã sống ngoài trời hai mươi năm mà chưa bao giờ có quả chín. Khu vườn có nằm trong giới hạn sinh thái của cây xoài không? Cây xoài có giữ được nơi này nếu không có người làm vườn không? Hãy dùng @fig:l1-03-tolerance.
:::
