---
title: Nhát cắt nhầm gene
source: content/F7-laboratory-methods/12-interfering/05-a-cut-in-the-wrong-gene.md
source_hash: "f03a9d68"
translator: agent:f7-ch12
reviewed_by: ""
---

Bạn tìm một con phố tên là Hàng Bút, và bạn xuống xe ở phố Hàng Bún. Một người lái taxi đang vội mắc lỗi này, và một phân tử đi tìm một từ cũng thế.

::: definition def:f7-12-off-target (Tác động ngoài đích) {lean="none: a term of laboratory practice"}
**Tác động ngoài đích** (off-target effect) là một thay đổi mà dụng cụ gây ra ở một chỗ khác với chỗ đã chọn, chẳng hạn một nhát cắt vào gene khác hay việc mất một RNA thông tin khác.
:::

## Ngẫu nhiên cho bao nhiêu chỗ gần khớp?

RNA dẫn đường của Cas9 có một từ gồm 20 chữ cái. Từ ấy khớp với đích mà không sai chữ nào. Cas9 lại hay bỏ qua lỗi. Trong một nghiên cứu với tế bào người, Yanfang Fu và cộng sự tìm những nhát cắt ở các chỗ giống với đích. Họ tìm thấy chúng với bốn trong sáu RNA dẫn đường, và ở cả những chỗ có đến năm chữ cái sai [@fu2013].

Vậy hãy đếm. Một hệ gene là một hàng dài gồm bốn chữ cái, và theo ngẫu nhiên, vài từ trong đó sẽ trông giống từ của bạn.

::: example ex:f7-12-near-matches (Chỗ gần khớp trong một hệ gene gieo bằng xúc xắc)
*Có bao nhiêu từ?* Mỗi chỗ trong 20 chỗ có một trong 4 chữ cái, vậy có $4^{20} = 1099511627776$ từ, hơn một triệu triệu.

*Bao nhiêu từ trong đó khác từ của bạn ở nhiều nhất ba chữ cái?* Có 1 từ không có chữ cái sai nào. Với một chữ cái sai, hãy chọn chỗ, có 20 cách, rồi chọn một trong 3 chữ cái còn lại. Với hai chữ cái sai, chọn 2 chỗ trong 20 chỗ, có 190 cách, và $3 \times 3$ cách chọn chữ cái. Với ba chữ cái sai có 1140 cách chọn chỗ và 27 cách chọn chữ cái. Cộng lại
$$ 1 + 20 \times 3 + 190 \times 9 + 1140 \times 27 = 32551 $$

*Có bao nhiêu vị trí?* Nấm men có khoảng 12,16 triệu chữ cái DNA. Cả hai mạch đều tính, nên một từ có thể bắt đầu ở khoảng 24,3 triệu vị trí.

*Ta chờ đợi bao nhiêu chỗ gần khớp?* Nếu mọi chữ cái thường gặp như nhau và được rút thăm,
$$ \frac{24300000 \times 32551}{1099511627776} \approx 0.72 $$

Một hệ gene 3 000 triệu chữ cái có khoảng 6 000 triệu vị trí. Ở đó, cũng phép tính ấy cho
$$ \frac{6000000000 \times 32551}{1099511627776} \approx 178 $$
chỗ gần khớp. Cứ 16 vị trí thì có một vị trí có hai chữ GG bên cạnh, và như thế còn khoảng 11.
:::

RNA nhỏ còn tệ hơn, vì chúng cần ít hơn. Aimee Jackson và cộng sự thấy rằng một RNA thông tin đã có thể bị vặn nhỏ khi mười một chữ cái liền nhau khớp [@jackson2003]. Một từ 11 chữ cái có $4^{11} = 4194304$ dạng, khoảng bốn triệu. Theo ngẫu nhiên, trong các RNA thông tin của bất cứ con vật nào cũng gặp nó nhiều lần.

## Một nhiễm sắc thể thật không được gieo bằng xúc xắc

Phép tính trên đúng cho những chữ cái được rút thăm. DNA thì không như thế. Chúng tôi đã đếm trên nhiễm sắc thể I của nấm men bánh mì, cái nhỏ nhất, với 230 218 chữ cái [@bussey1995]. @fig:f7-12-near-matches cho thấy kết quả.

::: figure fig:f7-12-near-matches {fig=f7-12-near-matches width=1 alt="Phần a: số vị trí có 4 đến 8 chữ cái sai, trên trục logarit. Đường cho các chữ cái rút thăm đi lên từ 0,16 đến 346, và các chấm của 200 từ rút thăm nằm trên đường ấy. Phần b: số từ có một chỗ gần khớp ở nơi khác, trong 1 000 từ. Phép tính cho 14, nhiễm sắc thể xáo trộn 30, và nhiễm sắc thể thật 174."}
Chỗ gần khớp trên nhiễm sắc thể I của nấm men bánh mì. (a) Các từ rút thăm, trung bình của 200 từ, so với phép tính cho chữ cái rút thăm. (b) Các từ lấy từ chính nhiễm sắc thể, và trong 1 000 từ có bao nhiêu từ có một chỗ khác chỉ khác nó ở nhiều nhất ba chữ cái. Chúng tôi tự đếm.
:::

Các từ rút thăm cư xử đúng như phép tính nói. Nhưng RNA dẫn đường không bao giờ mang một từ rút thăm. Nó mang một từ *lấy từ hệ gene*. Vì vậy chúng tôi lấy 2 000 từ từ chính nhiễm sắc thể này, và hỏi bao nhiêu từ trong đó có một chỗ gần khớp ở nơi khác trên nó. Nếu là rút thăm, ta chờ đợi
$$ \frac{460398 \times 32551}{1099511627776} \approx 0.0136 $$
tức khoảng 14 trên 1 000. Chúng tôi tìm thấy 348 trên 2 000, tức 174 trên 1 000.

Một phần của điều này đến từ các chữ cái: trên nhiễm sắc thể này, A và T thường gặp hơn C và G. Vì vậy chúng tôi xáo trộn mọi chữ cái của nó và đếm lại lần nữa. Lần này 59 từ trên 2 000 có một chỗ gần khớp, khoảng 30 trên 1 000. Các chữ cái làm con số tăng gấp đôi, và *thứ tự* của chúng làm nó lớn thêm sáu lần nữa.

Lí do của điều đó là lịch sử. Các gene và các đoạn nhiễm sắc thể đã được chép thành nhiều bản, và các bản ấy vẫn còn giống nhau. Vậy chỗ gần khớp nguy hiểm nhất không phải là chuyện tình cờ. Nó là một họ hàng của gene bạn chọn, với một công việc tương tự.

::: lab lab:f7-12-near-matches (Đếm chỗ gần khớp của một từ tự đặt) {kind=data data=yeast-chromosome-one hazard=0 minutes=50 people=none control="cùng một từ trong một bản xáo trộn của nhiễm sắc thể" alt="Một tờ giấy có một từ gồm 20 ô, và dưới nó là một hàng dài chữ cái, trong đó một cửa sổ được đóng khung và ba chữ cái của nó được đánh dấu là sai."}
*Câu hỏi.* Một từ không có nghĩa gì gần đúng trên một nhiễm sắc thể bao nhiêu lần?

*Dự đoán của bạn.* Hãy viết ra bạn chờ đợi bao nhiêu chỗ có nhiều nhất năm chữ cái sai trong 460 398 vị trí của cả hai mạch.

Bạn cần một máy tính có Python và thư mục của bộ dữ liệu `yeast-chromosome-one`. Không cần mạng.

1. *Rút một từ.* Với mỗi chữ cái, hãy tung một đồng xu hai lần: ngửa ngửa là A, ngửa sấp là C, sấp ngửa là G và sấp sấp là T. Hai mươi chữ cái làm thành một từ. Đừng lấy từ của một gene thật, vì bài thực hành này nói về ngẫu nhiên.
2. *Đọc chương trình.* Mở `count.py`. Tìm dòng so từ với một cửa sổ, và dòng tạo ra từ của mạch kia. Hãy nói bằng lời của bạn mỗi dòng làm gì.
3. *Đếm.* Chạy chương trình với từ của bạn. Nó in ra số vị trí cho mỗi số chữ cái sai, và bên cạnh là số chờ đợi khi rút thăm.
4. *Đối chứng của bạn.* Chạy lại với chữ "shuffled" đứng sau từ của bạn. Chương trình xáo trộn mọi chữ cái của nhiễm sắc thể. Vẫn những chữ cái ấy, và thứ tự của chúng không còn nghĩa gì nữa.
5. *So sánh.* Hãy viết ba cột cạnh nhau: nhiễm sắc thể, xáo trộn, rút thăm.

*Điều gì có thể sai?* Bốn chữ cái không thường gặp như nhau trên nhiễm sắc thể này: chỉ 39 trên 100 chữ là G hoặc C. Vì vậy một từ có nhiều A và T tìm được nhiều chỗ gần khớp hơn phép tính nói, cả trong nhiễm sắc thể thật lẫn trong bản xáo trộn. Và một từ là một trường hợp. Hãy xin ba bạn cùng lớp kết quả của họ.
:::

Với từ của chính chúng tôi, CTTGGACTAATTTCTTGTGA, chương trình tìm thấy 1 vị trí có bốn chữ cái sai, 3 vị trí có năm và 23 vị trí có sáu. Trong bản xáo trộn, nó tìm thấy 0, 2 và 17.

## Hai từ không có gì chung

Bạn không thấy được mọi nhát cắt nhầm, nhưng bạn có thể làm nó tự lộ ra. Hãy lấy một RNA dẫn đường thứ hai, với một từ khác của cùng gene. Đích của nó vẫn thế, còn các chỗ gần khớp của nó nằm ở nơi khác.

::: example ex:f7-12-two-guides (Hai RNA dẫn đường độc lập)
Giả sử, với số liệu tự đặt, cứ năm RNA dẫn đường thì có một cái đánh trúng một thứ khác làm tế bào chậm lại. Bạn gặp một RNA dẫn đường khiến tế bào mọc chậm. Có thể đó là do gene, hoặc có thể đó là cái một trong năm ấy.

Giờ một RNA dẫn đường thứ hai cũng gây ra như thế. Xác suất để *cả hai* cùng lạc, mỗi cái vì chỗ gần khớp của riêng nó, là $0.2 \times 0.2 = 0.04$. Với ba cái, đó là $0.2^3 = 0.008$.
:::

Chữ *độc lập* giữ cả phép tính. Hai RNA dẫn đường có chung nhiều thứ hơn là cái gene. Cả hai đều mang Cas9 vào, và cả hai đều làm đứt DNA, mà riêng điều đó đã có thể làm tế bào chậm lại. Nếu gene có một họ hàng gần, cả hai từ cũng có thể khớp với họ hàng ấy. Vì vậy cần một loại RNA dẫn đường thứ ba: loại cắt ở một chỗ mà theo hiểu biết hiện nay không gene nào bị hại. Nó cho thấy riêng một nhát cắt làm gì.

::: evidence ev:f7-12-signature (Mỗi RNA nhỏ có chữ kí riêng)
*Câu hỏi.* Một RNA nhỏ có chỉ vặn nhỏ đích của nó không?

*Phương pháp.* Jackson và cộng sự cho tế bào người nuôi cấy nhận vài RNA nhỏ khác nhau chống cùng một gene. Sau đó họ đo RNA thông tin của nhiều gene.

*Đối chứng.* Những RNA nhỏ khác nhau có chung một đích.

*Kết quả.* Kiểu thay đổi của các gene đi theo RNA nhỏ, chứ không theo đích. Trong số RNA thông tin bị thay đổi có những cái chỉ khớp mười một chữ cái liền nhau.

*Loại trừ.* Rằng mọi thay đổi đều do mất cái đích, vì khi ấy các kiểu thay đổi phải giống nhau.

*Còn bỏ ngỏ.* Bao nhiêu trong số các thay đổi này có ý nghĩa với tế bào [@jackson2003]. (Chỉ đọc phần tóm tắt.)
:::

Vậy quy tắc cũng giống như với RNA dẫn đường: hai từ khác nhau, cùng một kết quả, và tốt nhất là thêm một thí nghiệm phục hồi.

::: check chk:f7-12-shared-relative
Hai RNA dẫn đường nhắm vào gene R đều làm cây còi cọc. Một họ hàng gần của R có cùng các chữ cái ở cả hai chỗ. Hai RNA dẫn đường ấy có độc lập không? Bạn sẽ làm gì?
:::

::: check chk:f7-12-one-strand
Một sinh viên chỉ đếm chỗ gần khớp trên một mạch và được một nửa con số. Khi nào mạch kia đáng kể, và vì sao?
:::
