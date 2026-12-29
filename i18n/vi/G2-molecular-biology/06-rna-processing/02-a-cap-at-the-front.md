---
title: Cái mũ ở phía trước
source: content/G2-molecular-biology/06-rna-processing/02-a-cap-at-the-front.md
source_hash: "4da70372"
translator: agent:g2-ch06
reviewed_by: ""
---

Mùa thu năm 1973, Yasuhiro Furuichi làm việc với một loại virus của tằm. Các hạt virus này mang sẵn enzyme của mình, và trong ống nghiệm có bốn loại đơn vị cấu tạo, chúng làm ra RNA. Chúng làm ra rất ít. Rồi Furuichi thêm một phân tử nhỏ nữa, S-adenosylmethionine, nơi nhiều enzyme lấy nhóm methyl. Lượng RNA tăng lên gần một trăm lần [@furuichi2015].

Một nhóm methyl là một carbon với ba hydrogen. Vì sao việc làm ra một RNA dài lại phải chờ một thứ nhỏ như thế? Nhóm ấy hẳn phải nằm đâu đó trên RNA, và ở đó nó hẳn phải quan trọng. Hoá ra nó nằm ở đầu phía trước, tại một chỗ mà không khuôn nào quy định.

## Một nucleotide gắn ngược chiều

Hãy nghĩ xem một chuỗi RNA bắt đầu thế nào. Nucleotide đầu tiên có ba phosphate trên carbon 5', và chưa có gì dùng đến chúng. Mỗi nucleotide tiếp theo được nối vào đầu 3' trước nó, và bỏ lại hai phosphate của mình. Vì vậy một RNA mới có đầu 5' mang ba phosphate và đầu 3' mang một nhóm OH tự do.

Ở đầu 5' này, ba phản ứng nối tiếp nhau. Ở thú, một protein làm hai phản ứng đầu, và một enzyme thứ hai làm phản ứng thứ ba [@furuichi2015].

1. **Bỏ một phosphate.** Nước cắt phosphate ngoài cùng trong ba phosphate ở đầu 5' của RNA mới. Còn lại hai.
2. **Gắn một guanosine.** Cũng protein ấy lấy GTP, thả ra hai phosphate của nó, và nối phần còn lại, GMP, vào đầu RNA. Bây giờ lại có ba phosphate, hai của RNA và một của GMP. Chúng chạy từ carbon 5' của guanosine đến carbon 5' của nucleotide đầu tiên.
3. **Gắn một nhóm methyl.** Enzyme thứ hai chuyển một nhóm methyl từ S-adenosylmethionine sang nitrogen 7 của guanine mới. Nitrogen này giờ có bốn liên kết và một điện tích dương.

@fig:g2-06-cap cho thấy kết quả.

::: figure fig:g2-06-cap {fig=g2-06-cap width=1 alt="Một hình vẽ hoá học trên một hàng. Bên trái, một guanine có nhóm methyl màu đỏ và dấu cộng gắn vào một đường bị xoay nửa vòng. Carbon 5' của đường này chỉ sang phải. Từ đó một chuỗi ba nhóm phosphate chạy đến carbon 5' của đường thứ hai, đường này đứng thẳng và mang base A. Từ carbon 3' của đường thứ hai, một mũi tên cam dẫn xuống phần còn lại của bản tin."}
Cái mũ và nucleotide đầu tiên của một bản tin. Hãy đi theo chuỗi từ đường này sang đường kia: nó rời một carbon 5' và đến một carbon 5'. Vì vậy đường bên trái được vẽ lộn ngược. Nhóm methyl tô màu cho nitrogen 7 điện tích của nó. Base đầu tiên ở đây là A, như ở beta-globin người.
:::

Hãy nhìn hai đường. Bên trong một mạch RNA, một phosphate nối carbon 3' của một đường với carbon 5' của đường kế tiếp. Đó là [[phosphodiester-bond|liên kết phosphodiester]] của Tập F3. Ở mũ, *ba* phosphate nối một carbon *5'* với một carbon *5'*. Guanosine đứng trồng cây chuối.

::: definition def:g2-06-cap (Mũ 5') {lean="none: a term of chemistry and biology"}
**Mũ 5'** của một bản tin là một guanosine có nhóm methyl trên nitrogen 7. Nó được nối với nucleotide đầu tiên bằng một chuỗi ba phosphate, từ carbon 5' đến carbon 5'.
:::

Nhiều mũ còn có thêm nhóm methyl, trên đường của một hoặc hai nucleotide đầu tiên đứng sau chúng.

## Sớm, và chỉ ở đây

Mũ được đội vào sớm. RNA vẫn đang dài ra, và mới có khoảng 20 đến 40 nucleotide được làm ra [@furuichi2015]. Ở độ dài này, phần đầu của RNA vừa mới ló ra khỏi polymerase.

Những RNA nào có mũ? Đó là các bản tin do polymerase II làm ra trong những tế bào có nhân. Bản tin của vi khuẩn như *Escherichia coli* bắt đầu bằng ba phosphate và không có mũ như thế [@furuichi2015]. Ribosome của vi khuẩn tìm chỗ bắt đầu theo một cách khác, và Chương 8, Dịch mã, kể cách ấy.

## Mũ làm được gì

Một nhà hoá học có thể gỡ mũ ra. Điều đó cho một cách gọn gàng để hỏi mũ có ích gì.

::: evidence ev:g2-06-cap-matters (Mũ có quan trọng với dịch mã không?)
*Câu hỏi.* Khi một bản tin được dịch mã, nhóm methyl của mũ có cần thiết không?

*Tiên đoán.* Nếu mũ là vật trang trí, một bản tin không có nó được dịch mã tốt như trước. Nếu ribosome dựa vào nó, bản tin ấy hỏng việc, dù phần mã hoá vẫn nguyên vẹn.

*Phương pháp.* Các bản tin được xử lí để 7-methylguanosine rời ra còn phần còn lại của RNA vẫn nguyên. Chúng được cho vào một dịch chiết biết làm ra protein [@muthukrishnan1975].

*Đối chứng.* Cùng những bản tin ấy còn đủ mũ, trong cùng dịch chiết.

*Kết quả.* Không có 7-methylguanosine, các bản tin mất khả năng chỉ dẫn việc làm ra protein.

*Loại trừ.* Ý kiến rằng trong dịch chiết này, một mình trình tự của bản tin là đủ.

*Còn bỏ ngỏ.* Thí nghiệm không nói bộ phận nào của bộ máy nhận ra mũ. Vài năm sau, người ta tìm thấy một protein khoảng 24 000 gam trên mol bám vào các đầu có mũ [@sonenberg1978]. Chương 8, Dịch mã, kể nó làm gì. Một số bản tin của virus được dịch mã mà không cần mũ, nên quy tắc này có ngoại lệ.
:::

Công việc thứ hai là bảo vệ. Tế bào có những enzyme ăn RNA từ một đầu, từng nucleotide một. Những enzyme khởi hành từ đầu 5' nắm lấy một đầu có một phosphate, và cắt mối nối thông thường ở phía sau. Ở một bản tin có mũ, chúng gặp một guanosine quay phía 3' ra ngoài, và ba phosphate ở nơi chúng cần một. Năm 1977, Furuichi và các cộng sự đưa các bản tin có mũ và không mũ vào tế bào trứng ếch, và những bản tin có mũ tồn tại lâu hơn [@furuichi1977]. Mũ giống như cái đầu bịt nhựa của dây giày.

::: pitfall pit:g2-06-cap-copied (Mũ không có trong gene)
Bạn tìm mũ trong trình tự của một gene thì chỉ mất công. Guanosine ấy được một enzyme gắn vào RNA chứ không được sao. Chữ đầu tiên của một bản tin trong cơ sở dữ liệu là nucleotide đầu tiên *được sao*. Ở beta-globin người, đó là một chữ A.
:::

::: check chk:g2-06-three-prime-ends
Một RNA có mũ nhưng chưa có đuôi. Ở hai đầu của nó có bao nhiêu nhóm OH 3' tự do trên các đường, và bao nhiêu đầu 5' tự do?
:::

::: check chk:g2-06-label-phosphate
Bạn cho một dịch chiết GTP có phosphate *ngoài cùng* (phosphate thứ ba, hay gamma) mang tính phóng xạ. Nó làm ra một RNA có mũ, bắt đầu bằng A và có vài chữ G ở bên trong. Mũ hoàn chỉnh có tính phóng xạ không? Phần còn lại của chuỗi có không?
:::
