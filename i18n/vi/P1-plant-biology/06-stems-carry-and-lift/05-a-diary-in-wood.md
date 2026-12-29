---
title: Nhật kí trong gỗ
source: content/P1-plant-biology/06-stems-carry-and-lift/05-a-diary-in-wood.md
source_hash: "f751b64d"
translator: agent:p1-ch06
reviewed_by: ""
---

Một cây vân sam đã cưa nằm bên con đường rừng. Trên mặt cắt bạn thấy dải nhạt, đường sẫm, dải nhạt, đường sẫm, ra đến tận vỏ. Bạn có thể đặt ngón tay lên đúng năm mình sinh ra.

## Gỗ nhạt, gỗ sẫm

Ở phương bắc, tầng sinh mạch nghỉ vào mùa đông. Mùa xuân, khi lá mới cần nước, nó làm ra những ống rộng có thành mỏng. Phần gỗ này trông nhạt. Cuối mùa hè nó làm ra những tế bào hẹp có thành dày, và phần gỗ trông sẫm. Rồi nó dừng. Mùa xuân sau lại bắt đầu bằng những tế bào rộng, ngay cạnh những tế bào hẹp của mùa thu trước. Bước nhảy rõ nét ấy là cái đường mà bạn thấy.

::: definition def:p1-06-growth-ring (Vòng gỗ) {lean="none: a term of anatomy"}
**Vòng gỗ** là lớp gỗ mà tầng sinh mạch làm ra trong một kì sinh trưởng, từ lần nghỉ này đến lần nghỉ sau.
:::

Định nghĩa không nói "trong một năm". Bạn sẽ thấy vì sao. @fig:p1-06-trunk-wedge cho thấy các vòng cùng mọi thứ ở quanh chúng.

::: figure fig:p1-06-trunk-wedge {fig=p1-06-trunk-wedge width=1 alt="Một miếng cắt từ thân cây, như một miếng bánh. Từ giữa ra ngoài: gỗ lõi sẫm màu có năm vòng, gỗ dác nhạt màu có bốn vòng, một đường mảnh là tầng sinh mạch, lớp vỏ trong hẹp và nhạt, và lớp vỏ ngoài sẫm và xù xì. Trong mỗi vòng, một dải nhạt rộng được nối tiếp bằng một đường sẫm hẹp. Những đường mảnh chạy ra phía ngoài: các tia gỗ."}
Một miếng cắt từ một thân cây tưởng tượng có chín vòng. Vỏ cây được vẽ quá dày. Tia gỗ là những dải tế bào sống chạy từ vỏ vào trong.
:::

Phần gỗ nhạt ở phía ngoài là **gỗ dác**. Các ống của nó dẫn nước, và giữa các ống có tế bào sống cất giữ tinh bột. Phần giữa sẫm hơn của nhiều cây là **gỗ lõi**. Các ống của nó đã bị bịt, các tế bào sống đã chết, và nhựa cùng những chất khác trong đó làm nấm chậm lại [@halibretexts]. Khi thân cây lớn ra phía ngoài, phần gỗ dác ở trong cùng biến thành gỗ lõi. Vì thế nước không dâng lên trong cả thân cây. Ở phần lớn các cây, nước dâng lên trong những vòng ngoài.

Bề dày của một vòng cho biết tầng sinh mạch đã làm được bao nhiêu trong mùa ấy. Một mùa hè khô, một mùa xuân lạnh, sâu ăn lá hay bóng của cây bên cạnh cho ra một vòng mỏng. Nhưng một vòng mỏng quanh một thân to có thể chứa nhiều gỗ hơn một vòng rộng quanh một thân nhỏ.

::: proposition prop:p1-06-ring-area (Diện tích của các vòng)
Giả sử một thân cây tròn và lớn ra từ tâm của nó, và mỗi vòng có cùng bề rộng $w > 0$. Khi đó vòng $k$, đếm từ giữa ra, có diện tích
$$ A_k = (2k - 1)\, \pi w^2, $$
bằng $2k - 1$ lần diện tích của vòng thứ nhất. Tất cả $k$ vòng gộp lại có diện tích $k^2 \pi w^2$, bằng $k^2$ lần diện tích của vòng thứ nhất.
:::

::: proof
Sau $k$ vòng, thân cây là một hình tròn có bán kính $kw$, và diện tích của nó là $\pi (kw)^2 = k^2 \pi w^2$. Đó là khẳng định thứ hai. Vòng $k$ là phần mà hình tròn này có nhiều hơn hình tròn sau $k - 1$ vòng:
$$ A_k = \pi (kw)^2 - \pi ((k-1)w)^2 = \pi w^2 \left( k^2 - (k-1)^2 \right). $$
Vì $(k-1)^2 = k^2 - 2k + 1$, biểu thức trong ngoặc bằng $2k - 1$. Với $k = 1$ ta được $\pi w^2$, diện tích của vòng thứ nhất.
:::

::: example ex:p1-06-ring-twenty (Vòng thứ hai mươi)
Mỗi vòng rộng \qty{5}{mm}. Vòng thứ nhất là một cái đĩa có diện tích $3.14 \times 5^2 = 78.5$ milimét vuông.

*Vòng 20* có diện tích gấp $2 \times 20 - 1 = 39$ lần diện tích ấy: $39 \times 78.5 = 3061.5$ milimét vuông, tức là khoảng \qty{31}{cm^2}. Nó rộng bằng vòng thứ nhất, mà trong mỗi lát cắt nó chứa nhiều gỗ gấp 39 lần.

*Trường hợp kia.* Một cây mỗi năm làm ra cùng một diện tích gỗ thì có bán kính $5 \times \sqrt{20} = 22.4$ milimét sau 20 năm và $5 \times \sqrt{19} = 21.8$ sau 19 năm. Vòng 20 chỉ rộng 0,6 milimét.
:::

Vậy các vòng hẹp dần ra phía ngoài tự chúng chưa có nghĩa là cây đang suy yếu.

## So khớp các cuốn nhật kí

Một cái cây có thể để mất một năm. Trong một mùa hè khắc nghiệt, tầng sinh mạch có thể không làm ra gỗ ở một phía của thân. Trong một năm khác, sương giá để lại một đường giả. Làm sao một nhà khoa học về gỗ chắc chắn được về một năm cách đây 500 năm?

Bằng cách so sánh các cây. Các cây trong một thung lũng có chung thời tiết. Vì thế chúng có chung thứ tự vòng dày và vòng mỏng, như hai cuốn nhật kí viết trong cùng một thị trấn kể về cùng một cơn bão. @fig:p1-06-matching-rings cho thấy hai mẫu gỗ được đặt cạnh nhau như thế nào.

::: figure fig:p1-06-matching-rings {fig=p1-06-matching-rings width=1 alt="Hình a: hai thanh gỗ có các vòng, thanh này ở trên thanh kia. Thanh trên, lấy từ một cây đang sống, gồm các năm từ 1 đến 20 trước hôm nay. Thanh dưới là một cây xà cũ có 20 vòng. Các đường gạch nối ba vòng mỏng có mặt ở cả hai thanh, nên cây xà kết thúc ở 9 năm trước hôm nay. Hình b: bề rộng vòng của cả hai, vẽ thành hai đường trên cùng một trục năm. Trong những năm chung, hai đường cùng lên và cùng xuống."}
So khớp hai mẩu gỗ, với các số tự đặt. (a) Cây đang sống và cây xà cũ có chung một kiểu xếp các vòng mỏng. (b) Cũng các bề rộng ấy vẽ thành đường, sau khi cây xà đã được dời đến đúng chỗ. Phần chung dài 12 vòng.
:::

Nếu ở một cây thiếu mất một vòng, mọi vòng trước đó đều lệch một chỗ so với các cây khác, và lỗi ấy lộ ra. Cách làm này gọi là *định tuổi chéo*. Nó dẫn ngược về trước cả cây già nhất còn sống, từ gốc cây đến xà nhà rồi đến một khúc gỗ trong đầm lầy.

## Một trận hạn hán ở Angkor

::: evidence ev:p1-06-angkor-rings (Vòng gỗ của một cây trên núi nói gì về một thành phố?)
*Câu hỏi.* Trong vùng có một trận hạn hán kéo dài vào lúc thành phố Angkor ở Campuchia suy tàn, ở thế kỉ mười bốn và mười lăm, hay không?

*Phương pháp.* Brendan Buckley và cộng sự, trong đó có các nhà khoa học Việt Nam, khoan những lõi gỗ mảnh từ các cây *pơ mu*, *Chamaecyparis hodginsii* (còn gọi là *Fokienia hodginsii*), ở hai địa điểm trong Vườn quốc gia Bidoup Núi Bà. Các vòng gỗ trải từ năm 1030 đến năm 2008 [@buckley2010].

*Đối chứng.* Họ so khớp ba lõi trở lên của mỗi cây, rồi các cây với nhau, rồi hai địa điểm với nhau. Sau đó họ so các vòng với mức hạn hán đo được trong những năm có máy đo.

*Kết quả.* Các vòng giải thích được gần 35 phần trăm mức lên xuống của hạn hán đo được. Với những năm trước đó, chúng cho thấy trận hạn hán dài nhất vào giữa và cuối thế kỉ mười bốn, và một trận ngắn hơn mà gay gắt vào đầu thế kỉ mười lăm. Năm khô nhất trong tất cả là năm 1403.

*Loại trừ.* Khả năng khí hậu của vùng vẫn đều đặn vào lúc thành phố suy tàn.

*Còn bỏ ngỏ.* Khoảng 65 phần trăm mức lên xuống đến từ thứ khác. Và một trận hạn hán xảy ra vào lúc suy tàn thì chưa phải là nguyên nhân của sự suy tàn.
:::

Các cây ấy đứng trên núi cách Angkor hơn 500 km, và cùng một gió mùa nuôi cả hai nơi.

## Một vòng, một năm?

Ở vùng đất thấp nhiệt đới không có mùa đông. Cây ở đó có làm ra vòng không? Nhiều cây có, nếu có một mùa khô mà chúng nghỉ hoặc rụng lá. Những cây khác làm ra vòng mờ hoặc không có vòng.

*Cedrela* là một chi cây gỗ lớn ở Nam Mĩ. Jessica Baker và cộng sự định tuổi từng vòng bằng carbon phóng xạ. Các vụ thử bom trong những năm 1950 và 1960 đưa thêm carbon phóng xạ vào không khí trong vài năm, nên gỗ của những năm ấy mang một con dấu ngày tháng. Ở Bolivia, Ecuador và Venezuela, các cây đã làm ra mỗi năm một vòng. Ở Suriname chúng làm ra hai vòng, vì ở đó có hai mùa mưa [@baker2017].

::: example ex:p1-06-two-rings-a-year (Tuổi chỉ bằng một nửa)
Một cây *Cedrela* có 120 vòng. Ở Bolivia nó khoảng 120 tuổi. Ở Suriname nó khoảng $120/2 = 60$ tuổi.

Thân của nó có bán kính \qty{36}{cm}. Ở cả hai nơi, vòng trung bình rộng $360/120 = 3$ milimét. Nhưng ở Suriname cây lớn thêm $2 \times 3 = 6$ milimét mỗi năm, nhanh gấp đôi. Ai coi một vòng là một năm thì tính sai cả tuổi lẫn tốc độ lớn, sai gấp hai lần.
:::

Vậy một vòng là một kì sinh trưởng. Việc kì ấy dài một năm phải được kiểm tra cho từng nơi và từng loài.

::: check chk:p1-06-ring-ratio
Mọi vòng của một gốc cây đều rộng \qty{4}{mm}. Diện tích của vòng 8 gấp mấy lần diện tích của vòng 1? Vòng 8 chiếm bao nhiêu phần trong toàn bộ diện tích của tám vòng?
:::
