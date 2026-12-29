---
title: Khối lượng trên điện tích
source: content/F7-laboratory-methods/14-weighing/03-mass-over-charge.md
source_hash: "b8365cad"
translator: agent:f7-ch14
reviewed_by: ""
---

Một người thích đùa chế ra một cái cân: nó chỉ tổng khối lượng của tất cả những ai đứng lên, chia cho số người. Cân chỉ 60. Có hai người nặng tổng cộng 120 đứng đó, hay một người nặng 60? Con số không nói. Bạn phải đếm đầu người.

Máy khối phổ là loại cân ấy. Điện trường kéo hai điện tích mạnh gấp đôi, nên một phân tử mang hai điện tích cư xử như một phân tử có nửa khối lượng và một điện tích.

::: definition def:f7-14-mass-to-charge (Tỉ số khối lượng trên điện tích) {lean="none: a term of laboratory work"}
**Tỉ số khối lượng trên điện tích** của một ion, viết là $m/z$, là khối lượng của nó tính bằng dalton chia cho số $z$ các điện tích nguyên tố của nó. Một peptide có khối lượng $M$ mang $z$ proton thêm vào có

$$\frac{m}{z} = \frac{M + 1.00728\, z}{z} = \frac{M}{z} + 1.00728$$

trong đó 1,00728 là khối lượng của một proton.
:::

Nói bằng lời: khối lượng được chia đều cho các điện tích, và mỗi điện tích mang theo proton của chính nó. Với một điện tích, bạn thấy khối lượng cộng một proton. Với hai, bạn thấy *một nửa* khối lượng cộng một proton, và với ba là một phần ba cộng một proton.

::: example ex:f7-14-one-two-three (Một peptide, ba chỗ đứng)
Mảnh có màu NTDGSTDYGILQINSR có khối lượng 1752,828, tính từ các nguyên tử.

*Một proton.* $1752.828/1 + 1.007 = 1753.835$.

*Hai proton.* $1752.828/2 + 1.007 = 877.421$.

*Ba proton.* $1752.828/3 + 1.007 = 585.283$.

*Còn phép đo thì sao?* Trong tệp mở, peptide này được chọn ra ở 877,4216. Giá trị tính với nhiều chữ số hơn là 877,4212, nên hai số chênh nhau 0,0004.

*Điều cần nhớ.* Một loại phân tử có thể đứng ở ba chỗ trên cùng một biểu đồ. Ba đỉnh không phải là ba peptide.
:::

## Các đồng vị đếm giúp đầu người

Làm sao máy biết rằng 877,42 có hai điện tích? Bên phải đỉnh ấy có một hàng bạn đồng hành thấp dần, và chính chúng mách cho ta.

Cứ khoảng chín mươi nguyên tử carbon thì có một nguyên tử carbon-13, nặng hơn một neutron. Peptide của ta có 72 nguyên tử carbon. Một phân tử có toàn carbon-12 hầu như không phổ biến hơn một phân tử có đúng một [[isotope|đồng vị]] nặng. Nhiều phân tử có hai. Vậy peptide tạo ra một nhóm đỉnh, mỗi đỉnh cách đỉnh trước một neutron.

Thêm một neutron là thêm khoảng 1,003 về khối lượng, bất kể điện tích. Nhưng biểu đồ cho thấy khối lượng *chia cho* điện tích. Với một điện tích, các bạn đồng hành cách nhau 1. Với hai điện tích chúng cách nhau 1/2, và với ba điện tích là 1/3. @fig:f7-14-charges cho thấy ba nhóm.

::: figure fig:f7-14-charges {fig=f7-14-charges width=1 alt="Ba biểu đồ, mỗi biểu đồ có một nhóm đỉnh thấp dần về bên phải. Một proton: đỉnh đầu ở 1753,8, khoảng cách 1. Hai proton: đỉnh đầu ở 877,4, khoảng cách 1/2. Ba proton: đỉnh đầu ở 585,3, khoảng cách 1/3."}
Cùng một peptide với một, hai và ba proton, tính từ các nguyên tử của nó. Ba biểu đồ có cùng tỉ lệ trên trục ngang, nên so được các khoảng cách với nhau.
:::

Vậy điện tích bằng một chia cho khoảng cách giữa hai đỉnh cạnh nhau. Các đỉnh cách nhau nửa đơn vị nghĩa là hai điện tích, và thế là đếm xong đầu người.

::: example ex:f7-14-read-a-group (Từ một nhóm đỉnh đến một khối lượng)
Một nhóm đứng ở 619,31; 619,81 và 620,31. Đỉnh đầu cao nhất.

*Điện tích.* Khoảng cách là $619.81 - 619.31 = 0.50$, nên $z = 1/0.50 = 2$.

*Khối lượng.* Xoay lại công thức: $M = z \times (m/z - 1.00728)$. Ta được $2 \times (619.31 - 1.00728) = 1236.61$.

*Điều cần nhớ.* Khoảng cách trước, khối lượng sau.
:::

::: check chk:f7-14-three-tenths
Một nhóm đỉnh đứng ở 471,94; 472,27 và 472,61. Điện tích và khối lượng là bao nhiêu?
:::

## Chính xác đến đâu là chính xác?

Một cái cân phòng tắm sai một gam trên 70 kilôgam có sai số 14 phần triệu, hay 14 ppm. Sai số của máy khối phổ cũng được viết như vậy. Với peptide của ta, nó là $0.0004/877.42 = 0.5$ ppm. Các tác giả cho phép tìm kiếm trong khoảng 10 ppm, tức là 0,018 ở khối lượng 1 753.

Khối lượng là câu hỏi đầu tiên đặt cho cuốn sách, nên sai số nhỏ giúp nhiều. Trong tất cả các mảnh của protein nấm men, 83 mảnh nằm cách peptide của ta không quá 1 đơn vị. Trong khoảng 10 ppm chỉ có 6. Một cái cân tốt loại phần lớn các tên sai trước cả khi cuộc tìm kiếm bắt đầu.

Nhưng một trong sáu mảnh ấy là NEANTNYNLLSATNSK, một mảnh của một protein nấm men. Nó có 16 chữ, như mảnh của ta, và nó có *cùng* các nguyên tử. Cả hai có khối lượng 1752,8278. Ngay cả một phép cân hoàn hảo cũng không tách được hai mảnh này. Với mỗi peptide, ta cần nhiều hơn một con số.

::: pitfall pit:f7-14-second-peak (Nhầm đỉnh đầu tiên)
Ở một peptide lớn, đỉnh đầu của nhóm không còn là đỉnh cao nhất, và giữa đám nhiễu nó có thể bị bỏ sót. Khi ấy chương trình lấy đỉnh thứ hai làm đỉnh đầu, và khối lượng sai một đơn vị. Một phép tìm kiếm với cửa sổ hẹp sẽ bỏ lỡ tên đúng, và có thể tìm ra một tên sai. Vì vậy nhiều chương trình thử luôn cả đỉnh bên cạnh.
:::

## Hỏi gì về một khối lượng

*Cái gì được đo?* Một vị trí trên trục $m/z$. *Điều gì được giả định?* Một điện tích, đọc từ khoảng cách giữa các đỉnh, và rằng nó đến từ các proton. *Nó hỏng thế nào?* Sai điện tích, nhầm đỉnh đầu, một cái cân đã trôi lệch. *Bạn nên xin xem gì?* Cả nhóm đỉnh, và một chất đã biết trong cùng lần chạy, cho thấy cân được chỉnh tốt đến đâu.
