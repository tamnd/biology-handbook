---
title: Vì sao hoà trộn thất bại
source: content/G1-genetics/01-like-and-unlike/02-why-blending-fails.md
source_hash: 8ef727f7
translator: agent:g1-c1-01
reviewed_by: ""
---

Giả sử bạn chưa biết gì về di truyền học và phải đoán xem vì sao một đứa con lại giống cha mẹ nó. Phỏng đoán đơn giản nhất là mỗi cha mẹ cho đứa con một thứ tinh chất, và hai thứ ấy trộn vào nhau trong đứa con như hai chất lỏng trộn trong một cái cốc. Một cha mẹ cao và một cha mẹ thấp khi đó sẽ cho một đứa con cao trung bình; một bông hoa đỏ lai với một bông trắng sẽ cho màu hồng. Phỏng đoán này có một cái tên, di truyền hoà hợp, và trong gần suốt thế kỉ mười chín nó là quan điểm phổ biến. Nó khớp với khá nhiều điều ta thấy. Con cái thường rơi vào giữa cha mẹ, và bông hoa hồng từ phép lai đỏ với trắng dường như chứng minh điều đó.

::: definition def:blending-inheritance (Di truyền hoà hợp)
**Di truyền hoà hợp** là ý tưởng cho rằng một đứa con là sự hoà trộn của hai cha mẹ, như thể mỗi cha mẹ cho một thứ dịch và hai thứ ấy trộn vào nhau. Theo ý tưởng này, mọi đứa con là trung bình của cha mẹ nó, và một khi hai đặc điểm đã hoà trộn thì không đặc điểm nào của cha mẹ quay lại được mà không đổi.
:::

Rắc rối của hoà trộn không phải là nó chẳng bao giờ khớp. Mà là nó đưa ra hai dự đoán chắc nịch, và cả hai đều sai. Đòn tấn công rõ nhất vào nó không đến từ một nhà sinh học mà từ một kĩ sư. Năm 1867, Fleeming Jenkin điểm sách của Darwin về tiến hoá và nhấn vào một điểm khó về hoà trộn [@jenkin1867]. Thuyết chọn lọc tự nhiên của Darwin cần biến dị để tác động lên: một dạng mới, tốt hơn phải xuất hiện rồi lan ra. Nhưng nếu di truyền là một sự hoà trộn, Jenkin lập luận, thì một dạng mới đơn lẻ không thể lan ra chút nào. Nó bị nhấn chìm.

Lí do là số học. Một dạng mới, khi lần đầu xuất hiện, rất hiếm: một cây giữa nhiều cây. Nó chỉ có thể lai với những cây bình thường quanh nó, nên đời con của nó là một sự hoà trộn giữa dạng mới và dạng thường, nằm giữa hai bên. Những đời con ấy lại lai với các cây thường, và lớp con của chúng lại nằm giữa, và cứ thế. Mỗi thế hệ dạng mới bị giảm đi một nửa, trộn thêm vào đám đông, cho tới khi chẳng còn lại gì của nó. @fig:g1-01-blending-fade theo dõi một bông hoa nhạt mới khi nó phai dần.

::: figure fig:g1-01-blending-fade {fig=g1-01-blending-fade width=0.85 alt="Một hàng gồm năm cột, mỗi cột một thế hệ, từ trái sang phải. Ở cột đầu tiên, một bông hoa trắng đứng giữa nhiều bông hoa sẫm. Ở mỗi cột về bên phải, bông hoa khác biệt đơn lẻ được vẽ tiến một bước gần hơn tới màu sẫm của đám đông: trắng, rồi nhạt, rồi xám nhạt, rồi gần sẫm, rồi sẫm y như tất cả những bông còn lại. Một đường cong phía trên hàng giảm đi một nửa ở mỗi bước, có nhãn là tỉ phần của dạng mới, từ một phần hai xuống một phần ba mươi hai."}
Hoà trộn nhấn chìm một dạng mới. Một bông hoa nhạt đơn lẻ, chỉ lai với các láng giềng sẫm màu, cho đời con có màu ở giữa, rồi lại ở giữa nữa. Dưới hoà trộn, màu mới bị giảm một nửa mỗi thế hệ và sớm mất đi, và cả quần thể trôi về một giá trị trung bình.
:::

::: estimate est:swamping (Hoà trộn nhấn chìm một dạng mới nhanh đến đâu)
Một cây hoa trắng xuất hiện trong một cánh đồng lớn những cây hoa đỏ cùng loài. Dưới hoà trộn, lai nó với một láng giềng đỏ thì đời con màu hồng, nằm giữa. Lại lai chúng với các cây đỏ thì lứa sau còn nhạt hơn. Viết độ trắng của cây đỏ thường là $0$ và của cây trắng đầu tiên là $1$. Khi đó dòng hậu duệ mang
$$ 1,\ \tfrac12,\ \tfrac14,\ \tfrac18,\ \dots,\ \left(\tfrac12\right)^{n} $$
sau $n$ thế hệ lai với đỏ. Sau mười thế hệ, tỉ phần là $(1/2)^{10} \approx 1/1000$: màu trắng đã biến mất trước mắt ta. Hoà trộn không giữ lại một dạng mới; nó pha loãng dạng ấy đi. Chọn lọc tự nhiên sẽ chẳng còn gì để tác động lên.
:::

Đó là thất bại thứ nhất: dưới hoà trộn, chính biến dị tan biến đi. Trộn tự do bất kì độ trải nào của các dạng qua đủ nhiều thế hệ thì ai cũng kết thúc ở một giá trị trung bình, như một xô nhiều màu sơn khuấy thành một màu xám duy nhất. Thế nhưng thế giới sống đầy biến dị không tan biến. Hoa đỏ và hoa trắng tồn tại cạnh nhau hết thế hệ này đến thế hệ khác; mắt xanh không hoà trộn mất khỏi loài người. Có điều gì đó giữ cho các dạng tách biệt và nguyên vẹn, bất chấp mọi sự pha trộn mà việc sinh sản lẽ ra tạo ra.

Thất bại thứ hai còn sắc hơn nữa, và đó là điều chương này xoay quanh. Hoà trộn nói rằng một khi một đặc điểm đã trộn vào thì nó không thể quay lại mà không đổi, chẳng khác gì sơn hồng không thể trả lại màu trắng tinh. Vậy một đặc điểm biến mất ở một thế hệ lẽ ra phải mất hẳn, bị làm dịu vào trong hỗn hợp. Nhưng các đặc điểm vẫn quay lại. Một tính trạng có thể bỏ qua cả một thế hệ rồi xuất hiện lại, sắc nét và nguyên vẹn như xưa. Nếu điều đó xảy ra dù chỉ một lần, hoà trộn không thể là lời giải đúng, vì một hỗn hợp không có cách nào cất giữ một đặc điểm mà không lộ ra rồi trả nó lại nguyên vẹn. @sec:a-trait-that-returns cho thấy điều đó xảy ra, với chính các phép đếm của Darwin.

::: check chk:g1-01-blend-predicts
Hoà trộn đưa ra hai dự đoán hoá ra sai. Hãy nêu cả hai bằng lời của bạn, và với mỗi dự đoán cho một quan sát hằng ngày đi ngược lại nó.
:::

::: check chk:g1-01-swamp-number
Dùng @est:swamping. Một dạng mới xuất hiện dưới dạng một cây đơn lẻ và được lai với dạng thường ở mỗi thế hệ. Khoảng bao nhiêu tỉ phần của nó còn lại sau 5 thế hệ? Sau 10 thế hệ? Vì sao đây là một vấn đề cho thuyết của Darwin?
:::

::: check chk:g1-01-paint-test
Vì sao sơn hồng là một hình ảnh tốt cho di truyền hoà hợp, và điều duy nhất mà một tính trạng phải làm được nhưng sơn hồng không bao giờ làm được là gì?
:::
