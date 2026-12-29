---
title: Một gene bị cắt bỏ
source: content/F7-laboratory-methods/12-interfering/02-a-gene-cut-out.md
source_hash: "87050d61"
translator: agent:f7-ch12
reviewed_by: ""
---

Hai chiếc đĩa tròn đứng cạnh nhau. Trên đĩa trái, nấm men đã mọc thành hàng trăm chấm màu kem, còn trên đĩa phải có chín chấm. Hai đĩa nhận cùng một số tế bào. Môi trường trong đĩa có một chất chặn nấm men lại, trừ khi tế bào mang một gene đặc biệt. Chín chấm bên phải là những tế bào đã nhận gene ấy. Và nếu mọi việc suôn sẻ, chúng đã mất một gene khác để đổi lấy nó.

*Cái gì được đo?* Những tế bào sống được trong môi trường này. *Cái gì được giả định?* Rằng dấu đã vào đúng chỗ định trước, và không có gì khác trong tế bào thay đổi.

::: definition def:f7-12-gene-knockout (Loại bỏ gene) {lean="none: a term of genetics"}
**Loại bỏ gene** (gene knockout) là một thay đổi trong DNA của tế bào khiến một gene đã chọn không còn cho sản phẩm hoạt động. Thay đổi ấy được truyền cho mọi tế bào con.
:::

Trong tiếng Anh, từ này cũng gọi tên chủng hay con vật mang thay đổi ấy. Ở đây ta gọi chúng là chủng mất gene.

## Cuộc đổi chỗ ở nấm men

Nấm men bánh mì làm cho việc này trở nên dễ, như @fig:f7-12-gene-exchange cho thấy. Khi tế bào nhận một đoạn DNA có hai đầu khớp với một chỗ trên nhiễm sắc thể của chính nó, nó có thể đổi hai thứ cho nhau. Nó dùng chính những dụng cụ mà nó vẫn dùng để vá DNA bị đứt. Năm 1983, Rodney Rothstein biến thói quen này thành một phương pháp [@rothstein1983].

::: mechanism mech:f7-12-exchange (Đổi một gene lấy một dấu)
1. Người ta tạo một đoạn DNA có một *dấu* ở giữa. Dấu là một gene giúp tế bào sống được trong môi trường chặn mọi tế bào khác. Hai đầu của đoạn có cùng các chữ cái với DNA ở bên trái và bên phải gene X.
2. Trong tế bào, mỗi đầu nằm xuống cạnh chỗ khớp với nó trên nhiễm sắc thể.
3. Tế bào cắt và nối DNA ở hai chỗ khớp. Giờ dấu đứng trên nhiễm sắc thể, còn gene X nằm trên đoạn rời, và đoạn này bị mất.
4. Trên môi trường, chỉ tế bào có dấu mọc thành chấm. Trong DNA của chúng, đoạn nối từ X sang gene bên cạnh không còn nữa, và có một đoạn nối từ dấu sang gene bên cạnh.

::: figure fig:f7-12-gene-exchange {fig=f7-12-gene-exchange width=1 alt="Bốn phần. Phần a: một đoạn rời có dấu màu cam nằm giữa hai đầu kẻ sọc, phía trên một nhiễm sắc thể có gene X màu xanh nằm giữa hai đầu giống như thế. Phần b: các đầu nằm cạnh nhau và hai dấu chéo nối chúng. Phần c: nhiễm sắc thể mang dấu, còn đoạn rời mang X. Phần d: một đĩa có vài chấm, và dưới nó là một nhiễm sắc thể có dấu."}
Một gene của nấm men được đổi lấy một dấu như thế nào. (a) Một đoạn DNA có hai đầu khớp. (b) Các đầu gặp nhau. (c) Đổi chỗ. (d) Tế bào có dấu mọc lên. Không vẽ đúng tỉ lệ.
:::
:::

Ở nấm men, vài chục chữ cái khớp ở mỗi đầu đã đủ cho việc này [@wach1994]. Nhờ vậy người ta có thể đi qua cả hệ gene. Trong vòng đầu, 2 026 gene được lấy ra, mỗi chủng một gene. Trong số đó, 17 phần trăm là không thể thiếu: không có chúng, tế bào không sống được kể cả trong môi trường giàu nhất [@winzeler1999]. Vài năm sau, 96 phần trăm số gene đã được thử [@giaever2002].

## Một con chuột thiếu một gene

Ở chuột nhắt, cũng cuộc đổi chỗ ấy phải làm trong những tế bào còn có thể trở thành cả một con vật. Martin Evans tìm ra cách nuôi chúng, còn Oliver Smithies và Mario Capecchi tìm ra cách thay đổi một gene đã chọn [@evans1981; @smithies1985; @thomas1987]. Ba người cùng nhận giải Nobel Sinh lí học hoặc Y học năm 2007.

## Chiếc kéo được chỉ chỗ cắt

Tế bào sửa DNA hăng nhất ở nơi DNA bị đứt. Vậy ta có thể ngồi chờ một cuộc đổi chỗ, hoặc có thể làm đứt DNA ở chỗ đã chọn. Một cặp phân tử của vi khuẩn làm được điều đó. Protein Cas9 là chiếc kéo. Một RNA ngắn, gọi là *RNA dẫn đường*, bảo nó cắt ở đâu. RNA dẫn đường mang khoảng 20 chữ cái. Cas9 mở DNA ra ở chỗ này chỗ kia, và ở nơi các chữ cái của RNA dẫn đường bắt cặp được với một mạch, nó cắt cả hai mạch [@jinek2012]. Bên cạnh chỗ ấy còn phải có một dấu hiệu ngắn cố định, và với loại Cas9 thông dụng, đó là hai chữ GG với một chữ bất kì đứng trước. Phương pháp này được biết dưới tên CRISPR, và Tập S19 kể thêm về nó ([[gene-editing>|chỉnh sửa gene]]).

@fig:f7-12-cut-and-repair cho thấy chuyện xảy ra tiếp theo, và phần này là việc của tế bào.

::: figure fig:f7-12-cut-and-repair {fig=f7-12-cut-and-repair width=1 alt="Ở trên cùng, Cas9 với RNA dẫn đường của nó ngồi trên một đoạn DNA và đã cắt cả hai mạch. Hai mũi tên đi xuống. Bên trái hai đầu được nối lại và thiếu hai chữ cái, đánh dấu màu cam. Bên phải một đoạn rời có hai đầu khớp làm khuôn, và một thay đổi định trước nằm trong DNA."}
Một nhát cắt và hai cách vá. Bên trái, tế bào nối hai đầu lại, và vài chữ cái có thể bị mất hay được thêm vào. Bên phải, nó chép theo một đoạn có hai đầu khớp.
:::

Chiếc kéo chỉ cắt. Nếu không có gì khác, tế bào nối hai đầu lại. Nó thường nối không có lỗi, và khi ấy chiếc kéo lại cắt. Sớm hay muộn, vài chữ cái bị mất hoặc được thêm vào. Nếu có một đoạn với hai đầu khớp, tế bào có thể dùng nó làm khuôn. Ở nấm men bánh mì, cách thứ hai này chạy tốt đến mức gần như mọi tế bào sống sót đều đã nhận đoạn ấy, khi nhát cắt và khuôn đến cùng nhau [@dicarlo2013].

::: example ex:f7-12-out-of-step (Lệch nhịp)
Một gene được đọc theo từng nhóm ba chữ cái. Hãy lấy một câu gồm những từ có ba chữ cái:

CON MÈO NẰM BÊN CÁI BÀN

Bỏ mất chữ M của từ thứ hai, rồi vẫn đọc theo nhóm ba:

CON ÈON ẰMB ÊNC ÁIB ÀN

Mọi từ sau chỗ trống đều hỏng. Bỏ mất ba chữ liền nhau, M, È và O, thì chỉ mất một từ:

CON NẰM BÊN CÁI BÀN

Vậy khi mất 1, 2, 4, 5, 7 hay 8 chữ cái, việc đọc bị lệch nhịp, còn khi mất 3, 6 hay 9 thì không. Nếu mọi độ dài đều thường gặp như nhau, cứ ba nhát cắt thì hai nhát làm hỏng gene.

Các lần vá thật ưa một số độ dài hơn, nên không ai tin vào con số này. Người ta đọc từng chủng, từng chữ cái một.
:::

Tập F6 gọi nhịp ba ấy là [[reading-frame>|khung đọc]].

## Gene đã mất chưa, và có phải chỉ mất gene này không?

Một chấm trên đĩa là một lời hứa. Bốn câu hỏi theo sau, và mỗi câu có phép thử riêng.

| Câu hỏi | Nhìn vào đâu |
| --- | --- |
| Dấu có ở đúng chỗ không? | chép một đoạn bắt đầu trong dấu và kết thúc ở gene bên cạnh (Chương 9), hoặc đọc các chữ cái (Chương 11) |
| Protein đã mất chưa? | làn của chủng này trên bản thấm phải trống (Chương 2) |
| Gene bên cạnh có nguyên vẹn không? | đo sản phẩm của gene kế bên |
| Mọi thứ còn lại có như trước không? | so vài chủng được tạo ra độc lập với nhau |

Ở nấm men các gene đứng sát nhau, nên câu thứ ba là đáng hỏi. Taly Ben-Shitrit và cộng sự xem lại những bộ kết quả lớn làm với các chủng nấm men. Trong 7 đến 15 phần trăm trường hợp, sự thay đổi đến từ một gene *bên cạnh* bị hỏng việc mà lại được gán cho gene đã mất [@benshitrit2012].

Câu thứ tư còn khó chịu hơn, vì chuyện ấy tự đến. Nếu một chủng mất gene mọc hơi kém, bất cứ tế bào con nào gặp may với một thay đổi thứ hai sẽ vượt lên trước những tế bào khác. Xinchen Teng và cộng sự nghiên cứu bộ sưu tập chủng nấm men và thấy ở phần lớn các chủng có thêm một gene bị thay đổi [@teng2013]. Vậy chủng trong tủ đông là chủng mẹ bớt đi một gene, cộng với mọi chuyện đã xảy ra từ đó đến nay.

::: check chk:f7-12-short-band
Một chủng tự đặt mất bốn chữ cái ở gần cuối gene X. Bản thấm không có vạch ở 102 kDa và có một vạch mới ở 85 kDa. Đây có phải là một chủng mất gene không? Bạn cần biết điều gì?
:::

::: check chk:f7-12-one-dot
Dana lấy đúng một chấm từ đĩa, nuôi nó thành một bình, và đo ba lần. Tế bào mọc chậm. Hãy nêu hai lí do không liên quan gì đến gene X.
:::
