---
title: Liên kết peptide phẳng
source: content/M1-proteins-and-enzymes/04-helices-sheets-and-turns/01-the-flat-peptide-bond.md
source_hash: "fca43b97"
translator: agent:m1-ch04
reviewed_by: ""
---

Hoà một ít N-acetylglycine vào nước nóng rồi để nguội, và những tinh thể nhỏ trong suốt mọc lên. Phân tử này là một amino acid có một liên kết peptide. Một chùm tia X chiếu qua một tinh thể như thế cho biết chỗ của từng nguyên tử. Ở Pasadena, Robert Corey và những người khác đã làm việc này với các amino acid đơn lẻ và với vài phân tử có một liên kết peptide. Mọi mô hình đều được dựng từ bảng ngắn các chiều dài và các góc của họ [@pauling1951helix].

Một con số trong bảng không khớp với hình ảnh quen thuộc về liên kết này.

## Sáu nguyên tử trong một mặt phẳng

Bạn đã biết liên kết peptide từ Tập F3, Chương 15: nó là một [[amide]]. Nhóm acid của một amino acid nối với nhóm amino của amino acid kế tiếp, và nước rời đi. Phần còn lại của mỗi amino acid trong chuỗi gọi là một [gốc]{.idx}. Carbon mang mạch bên là carbon alpha, viết là $\mathrm{C_\alpha}$.

::: definition def:m1-04-peptide-bond (Liên kết peptide) {lean="none: a term of chemistry, not a statement of mathematics"}
**Liên kết peptide** là liên kết amide giữa carbon carbonyl của một gốc và nitrogen của gốc kế tiếp trong chuỗi.
:::

Bây giờ hãy so sánh hai liên kết của cùng một nitrogen. Với carbon alpha của chính gốc mình, nó có một liên kết đơn thông thường, dài 0,146 nm. Đến carbon carbonyl thì khoảng cách chỉ là 0,133 nm. Cả hai đều là liên kết giữa carbon và nitrogen, vậy mà một cái ngắn hơn một phần mười. Liên kết ngắn hơn thì giữ nhiều electron hơn.

Những electron ấy đến từ nitrogen, nơi có một cặp electron không cần cho ba liên kết của nó. Ở cạnh nhóm carbonyl, cặp này trải ra trên nitrogen, carbon và oxygen. Ở Tập F3, Chương 6, bạn đã gặp sự trải ra như thế với tên [[resonance|cộng hưởng]]. @fig:m1-04-peptide-plane cho thấy hai công thức mà chúng ta cần để vẽ một phân tử. Phân tử thật lúc nào cũng nằm giữa hai công thức ấy. Pauling cho rằng phần liên kết đôi chiếm gần một nửa [@pauling1951helix].

::: figure fig:m1-04-peptide-plane {fig=m1-04-peptide-plane width=1 alt="Ở trên, hai công thức của cùng một nhóm sáu nguyên tử với một mũi tên hai đầu ở giữa. Ở công thức bên trái, carbon và oxygen dùng chung hai cặp electron và nitrogen có một cặp riêng. Ở công thức bên phải, carbon và nitrogen dùng chung hai cặp, oxygen có ba cặp và một dấu trừ, còn nitrogen có một dấu cộng. Dưới bên trái, một tấm phẳng màu xám chứa cả sáu nguyên tử, với các chiều dài 0,146, 0,133, 0,152 và 0,123 nanômét và khoảng cách 0,38 nanômét giữa hai carbon alpha ở hai phía đối nhau. Dưới bên phải, tấm phẳng cis, trong đó hai carbon alpha ở cùng một phía."}
Liên kết peptide. Trên: hai công thức cộng hưởng của cùng một nhóm. Dưới: tấm phẳng sinh ra từ đó, ở dạng trans thường gặp và ở dạng cis hiếm gặp. Đường màu là liên kết peptide. Các chiều dài là trung bình mà chúng tôi lấy từ mười protein được đo rất chi tiết.
:::

Một liên kết đôi không quay, như bạn đã biết từ Tập F3, Chương 4. Một liên kết đôi một nửa thì chống lại sự quay. Vì thế carbon, oxygen, nitrogen, hydrogen của nitrogen và hai carbon alpha ở hai bên nằm trong một mặt phẳng. Hãy hình dung sáu nguyên tử này là một tấm nhỏ và cứng. Một protein là một chuỗi những tấm như thế.

## Vặn thì tốn bao nhiêu

Tấm phẳng cứng đến đâu? Hãy xoay một nửa của nó so với nửa kia một góc $\delta$. Khi đó các electron của nitrogen xen phủ ít hơn với nhóm carbonyl, và phần lợi do cộng hưởng nhỏ lại. Nói bằng lời: cái giá bằng toàn bộ phần lợi nhân với bình phương của sin góc xoay. Viết bằng kí hiệu:
$$ E_\mathrm{twist} = A \sin^2 \delta. $$
Pauling và Corey lấy toàn bộ phần lợi $A$ bằng khoảng 30 kcal cho mỗi mol, tức khoảng \qty{126}{kJ/mol} [@pauling1951sheet]. Công thức này là một mô hình, và giá trị ấy là một số làm tròn của thời đó.

::: example ex:m1-04-cost-of-a-twist (Vặn một tấm đi 10, 20 và 90 độ)
Với 10 độ, sin bằng 0,174 và bình phương của nó là 0,0302. Vậy
$$ E_\mathrm{twist} = \qty{126}{kJ/mol} \times 0.0302 = \qty{3.8}{kJ/mol}. $$
Với 20 độ, bình phương của sin là 0,117, và cái giá là \qty{14.7}{kJ/mol}. Ở 90 độ, sin bằng 1, và mất trọn \qty{126}{kJ/mol}.

Chuyển động nhiệt ở nhiệt độ phòng cấp khoảng \qty{2.5}{kJ/mol} cho một chuyển động như thế. Vì thế vặn vài độ thì gần như không tốn gì, còn vặn 20 độ thì phải có thứ khác trả giá.
:::

Vậy tấm phẳng thì cứng, nhưng không cứng như thép. Ngày nay ta có thể kiểm tra điều này ngay trong protein.

::: evidence ev:m1-04-how-flat (Liên kết peptide trong protein có phẳng không?)
*Câu hỏi.* Tấm phẳng được tìm thấy trong tinh thể của những phân tử nhỏ. Còn một protein thì kéo chuỗi của nó từ nhiều phía. Ở đó liên kết có còn phẳng không?

*Phương pháp.* Góc giữa hai nửa được đo trên toạ độ các nguyên tử. Nó bằng 180 độ với một liên kết trans phẳng. Donald Berkholz và cộng sự lấy 32 549 liên kết từ các protein được đo đến \qty{0.10}{nm} hoặc mịn hơn [@berkholz2012]. Cho chương này, chúng tôi làm như thế với mười protein cùng loại và 2 165 liên kết trans.

*Đối chứng.* Những phép đo thô không chứng minh được gì ở đây, vì các chương trình máy tính đặt các nguyên tử đã được dặn trước là liên kết phải phẳng. Vì thế chỉ tính những ảnh mịn nhất, nơi dữ liệu nặng hơn lời dặn ấy. Liên kết trong các phân tử nhỏ, nơi không cần lời dặn nào, là phép so sánh thứ hai.

*Kết quả.* Trong nghiên cứu lớn, trung bình là 179,1 độ, với độ lệch chuẩn 6,3. Mười protein của chúng tôi cho 179,1 và 6,2. Các phân tử nhỏ phân tán gần như thế, 5,9 độ. Trong tập của chúng tôi, 89 trong 100 liên kết lệch khỏi mặt phẳng không quá 10 độ, và độ lệch lớn nhất là 27 độ.

*Loại trừ.* Một liên kết quay tự do sẽ cho mọi góc từ 0 đến 360 độ. Một liên kết phẳng không có ngoại lệ cũng bị loại trừ.

*Còn bỏ ngỏ.* Hiếm khi nói được vì sao một liên kết bị uốn mà liên kết bên cạnh thì không.
:::

## Trans và cis

Một tấm phẳng có thể phẳng theo hai cách. Hai carbon alpha có thể đứng ở hai phía đối nhau của liên kết peptide hoặc ở cùng một phía. Đây là [[cis-trans-isomerism|đồng phân cis-trans]] của Tập F3, Chương 4. Ở dạng trans, hai carbon alpha cách nhau 0,38 nm và các mạch bên của chúng có đủ chỗ. Ở dạng cis, chúng chỉ cách nhau khoảng 0,30 nm và va vào nhau.

Vì thế hầu hết các liên kết peptide là trans. David Stewart và cộng sự xem 31 005 liên kết đứng trước một gốc không phải proline và tìm thấy 17 liên kết ở dạng cis. Trước proline họ tìm thấy 99 trong 1 534, tức 6,5 trong 100 [@stewart1990].

Vì sao là proline? Mạch bên của nó vòng lại và gắn vào chính nitrogen của nó. Vì thế nitrogen này mang hai nguyên tử carbon và không có hydrogen. Dù tấm phẳng nằm theo cách nào, một trong hai carbon ấy cũng gần carbon alpha đứng trước. Trans không còn tốt hơn cis nhiều nữa.

Trong 2 168 liên kết của mười protein, chúng tôi tìm thấy 3 liên kết ở dạng cis, hai trong số đó đứng trước proline.

Khoảng cách 0,38 nm giữa hai carbon alpha cạnh nhau là một số đáng nhớ. Nó như nhau ở mọi tấm trans, dù chuỗi đi thế nào.

::: check chk:m1-04-which-bond-is-short
Một nitrogen trong chuỗi có hai liên kết với carbon, dài 0,146 và 0,133 nm. Cái nào là liên kết peptide, và làm sao bạn biết?
:::
