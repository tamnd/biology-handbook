---
title: Tổ hợp mới và dòng mới đến
source: content/E1-evolution/04-where-variation-comes-from/07-new-mixtures-and-new-arrivals.md
source_hash: db8aa5a1
translator: agent:e1-ch04
reviewed_by: ""
---

Một cây cà chua trồng có quả to và đỏ, còn một họ hàng hoang dại của nó có quả nhỏ và xanh. Lai hai cây ấy, lai các cây lai với nhau, rồi nhìn thế hệ cháu. Bạn sẽ trông đợi chúng nằm đâu đó giữa hai cây ông bà. M. C. deVicente và Steven Tanksley đo 11 tính trạng trong một phép lai như vậy, và ở 8 trong 11 tính trạng một số cây cháu nằm *ngoài* khoảng của hai cây ông bà [@devicente1993]. Một số giá trị ở trên cây ông bà cao hơn, và một số ở dưới cây thấp hơn. Không cần đột biến nào cho việc này. Các dạng mới đến từ đâu?

Cho đến giờ chương này chỉ nói về đột biến, vì đột biến là nguồn của các *allele* mới. Nhưng chọn lọc tác động lên cả sinh vật, và một sinh vật mang một tổ hợp allele. Những tổ hợp mới của các allele cũ cũng là những dạng mới.

## Trộn những gì đã có

Mỗi trứng và mỗi tinh trùng nhận một allele của mỗi gene, và các nhiễm sắc thể được chia một cách tình cờ. Trao đổi chéo làm sự trộn mịn hơn, vì nó nối các phần của hai nhiễm sắc thể trong một cặp. Kết quả là [tái tổ hợp di truyền]{.idx}: các tổ hợp mới của những allele đã tồn tại.

Hãy lấy một cây bố mẹ có hai allele khác nhau ở mỗi gene trong $n$ gene nằm trên các nhiễm sắc thể khác nhau. Mỗi gene cho một giao tử hai lựa chọn, và các lựa chọn độc lập với nhau. Vậy số loại giao tử nhân đôi với mỗi gene, và nó bằng $2^n$.

::: example ex:e1-04-mixtures (Một cặp có thể tạo ra bao nhiêu tổ hợp)
Một cây có hai allele khác nhau ở mỗi gene trong 10 gene nằm trên 10 nhiễm sắc thể khác nhau. Nó tạo ra
$$ 2^{10} = 1024 $$
loại giao tử. Đời con của cây này và một cây khác cùng loại có ba kiểu gene có thể có ở mỗi gene, nên có $3^{10} = 59{,}049$ kiểu gene có thể có. Không allele nào là mới. Từ 20 allele, hai allele ở mỗi gene trong mười gene, một cặp có thể tạo ra nhiều loại con hơn số con mà nó sẽ có được.
:::

Giờ thì cây cà chua không còn là một câu đố. Giả sử ba gene cộng vào kích thước của một chiếc lá. Một cây bố mẹ mang các allele làm tăng ở gene thứ nhất và thứ hai, còn cây kia mang allele làm tăng ở gene thứ ba. Không cây nào có cả ba. Một số cây cháu gom được mọi allele làm tăng và vượt cây bố mẹ lớn hơn, còn một số không gom được allele nào và rơi xuống dưới cây nhỏ hơn.

::: definition def:e1-04-transgressive (Phân li tăng tiến) {lean="none: a definition of life science with no formal content"}
**Phân li tăng tiến** là sự xuất hiện, ở các thế hệ sau của một phép lai, những đời con có tính trạng nằm ngoài khoảng của hai cây bố mẹ. Nguyên nhân thường gặp là mỗi bố mẹ mang allele làm tăng ở một số gene và allele làm giảm ở những gene khác, nên tái tổ hợp có thể đưa mọi allele làm tăng, hoặc mọi allele làm giảm, vào cùng một đời con.
:::

Điều này thường gặp. Một khảo sát lấy 171 nghiên cứu về các phép lai ở thực vật và động vật. Trong 155 nghiên cứu, ít nhất một tính trạng vượt ra ngoài khoảng của bố mẹ, và 44 phần trăm trong tất cả 1229 tính trạng được đo cũng vậy [@rieseberg1999]. Nghiên cứu cà chua có thể lần theo nguyên nhân tới các gene. Nó tìm thấy 74 vị trí trong hệ gene có ảnh hưởng lên 11 tính trạng. Ở 36 phần trăm số vị trí đó, allele tác động theo hướng *ngược* với điều bạn sẽ đoán từ cây bố mẹ mang nó. Vậy một cây bố mẹ thấp về một tính trạng vẫn có thể mang những allele làm tăng tính trạng ấy.

Tái tổ hợp có một mặt thứ hai, mà Chương 10 của tập này sẽ bàn tới. Nó phá vỡ những tổ hợp tốt cũng dễ như nó tạo ra chúng.

## Allele từ bên ngoài

Năm 1983 một đôi sói (*Canis lupus*) sinh sản ở Scandinavia, nơi sói đã vắng bóng nhiều năm. Mọi con sói của vùng này đều sinh ra từ hai con lập đàn. Quần thể lớn gần nhất sống ở Phần Lan và Nga, xa về phía đông. Trong phần còn lại của thập niên, quần thể dừng ở mức một nhúm con vật, họ hàng sinh sản với nhau. Rồi một con sói lạ đến, và @fig:e1-04-wolves cho thấy điều xảy ra sau đó.

::: evidence ev:e1-04-one-wolf (Một kẻ nhập cư)
*Câu hỏi.* Sự xuất hiện của một con vật lạ làm gì với biến dị di truyền của một quần thể nhỏ và khép kín?

*Phương pháp.* Carles Vilà và các cộng sự đọc 19 đoạn DNA lặp ngắn, mỗi đoạn ở một vị trí trong hệ gene, ở những con sói Scandinavia sinh trước và sau năm 1991. Họ tính tỉ lệ các vị trí mà tại đó một con sói có hai allele khác nhau [@vila2003].

*Quan sát.* Không ai có thể làm điều này như một thí nghiệm với một quần thể thứ hai không bị tác động ở bên cạnh, nên không có nhóm đối chứng. Phép so sánh là giữa các năm trong một quần thể. Những con sói của quần thể phía đông dùng để cho thấy một allele mới có thể đã đến từ đâu.

*Kết quả.* Trước năm 1991 mỗi vị trí có nhiều nhất bốn allele, đúng như hai con lập đàn có thể mang. Tỉ lệ ấy giảm từ 0,70 năm 1983 xuống 0,49 ở những con sói sinh từ 1985 đến 1990. Năm 1991 một con đực sinh sản, và các allele của nó khớp với các allele của quần thể phía đông. Trong sáu con sói con sinh năm 1991 và 1992 có mười allele chưa từng thấy trước đó. Tỉ lệ tăng lên 0,62 ở những con sói sinh từ 1991 đến 1995. Trong 72 con sói sinh sau năm 1993, 68 con mang ít nhất một allele của nó.

*Loại trừ.* Kết quả loại trừ khả năng đột biến mới đã đem đến mười allele ấy. Mười allele mới ở 19 vị trí trong hai năm, tất cả đều đã biết ở phía đông và đều nằm trong đàn con của một con đực, khớp với một kẻ nhập cư chứ không khớp với một loạt lỗi dồn dập.

*Còn bỏ ngỏ.* Số lượng sói cũng bắt đầu tăng sau năm 1991, khoảng 29 phần trăm mỗi năm. Con sói nhập cư là một nguyên nhân có khả năng, vì trước đó họ hàng đã sinh sản với nhau. Với một quần thể và một sự kiện, không thể loại bỏ những nguyên nhân khác đã thay đổi cùng lúc.
:::

::: figure fig:e1-04-wolves {fig=e1-04-wolves width=0.95 alt="Một đồ thị tỉ lệ của 19 vị trí trong hệ gene có hai allele khác nhau ở một con sói, theo năm sinh của sói từ 1983 đến 1995. Một điểm ở 1983 đứng ở 0,70. Một cột trải trên các năm 1985 đến 1990 đứng ở 0,49. Một đường đứt nét thẳng đứng ở 1991 ghi một con đực đến. Một cột bằng màu nhấn trải trên các năm 1991 đến 1995 đứng ở 0,62. Các thanh sai số mảnh 0,03 đứng trên hai cột."}
Tỉ lệ các vị trí trong hệ gene mà tại đó một con sói Scandinavia có hai allele khác nhau. Nó giảm trong lúc vài con họ hàng sinh sản với nhau, và nó tăng sau khi một con đực từ phía đông sinh sản năm 1991. Các thanh sai số cho thấy một sai số chuẩn [@vila2003].
:::

Sự di chuyển của allele từ quần thể này sang quần thể khác nhờ các cá thể sinh sản được gọi là dòng gene. Phần trình bày đầy đủ của nó ở một tập sau ([[gene-flow>]]). Với một quần thể, nó làm điều mà đột biến làm, vì nó thêm những allele mà quần thể chưa có, nhưng nó có thể làm điều ấy trong một bước và ở nhiều gene cùng lúc.

Hãy so sánh hai tốc độ bằng một chuỗi nguyên nhân. Một con sói mang hai allele ở mỗi gene, nên nó có thể thêm tới hai allele ở mỗi gene trong hàng nghìn gene, trong một lứa đẻ. Bằng đột biến, một gene nhất định của người thay đổi ở khoảng một trong một trăm nghìn giao tử (Tập G1). Nếu sói phần nào giống như vậy, một quần thể mười con nuôi năm con non mỗi năm truyền đi mười bản sao của mỗi gene mỗi năm. Khi ấy một allele mới ở một gene nhất định đến một lần trong khoảng mười nghìn năm. Với một quần thể nhỏ, một kẻ lạ trước cửa là nguồn nhanh hơn hẳn.

::: compare cmp:e1-04-three-sources (Ba nguồn của biến thể)
| | Đột biến | Tái tổ hợp | Dòng gene |
| --- | --- | --- | --- |
| Đem đến cái gì | Allele mới | Tổ hợp mới của các allele | Allele từ một quần thể khác |
| Có mới với loài không? | Có, hoặc đã từng mất đi | Tổ hợp thì có thể mới | Không |
| Nhanh đến đâu trong một quần thể nhỏ | Chậm | Trong mỗi thế hệ có sinh sản hữu tính | Trong một bước, khi một kẻ lạ sinh sản |
| Có đi theo nhu cầu không? | Không | Không | Không |
:::

Hàng cuối như nhau cho cả ba. Các nhiễm sắc thể được chia một cách tình cờ, không để ý tổ hợp nào sẽ sống tốt, và một con sói đi bộ một nghìn kilômét không biết bầy sói thiếu những allele nào. Cả ba nguồn đều cung cấp. Cái gì trở nên phổ biến được quyết định sau đó, bởi chọn lọc và bởi sự tình cờ, là chủ đề của ba chương tiếp theo.

Rốt cuộc, mỗi allele được trộn hay được mang đi đều từng là một đột biến. Không có đột biến, tái tổ hợp sẽ hết những cặp mới để tạo ra, và dòng gene sẽ chỉ mang đi những gì cả hai phía đều đã biết. Đột biến thì chậm, và nó là nguồn của hai nguồn kia.

::: check chk:e1-04-two-short-parents
Hai cây có chiều cao trung bình được lai với nhau, và một số cây cháu cao hơn cả hai. Không có đột biến nào xảy ra. Hãy giải thích vì sao điều này có thể xảy ra.
:::

::: check chk:e1-04-new-to-whom
Một allele là mới với sói Scandinavia và cũ ở những con sói phía đông. Nguồn nào đã đem nó đến, và nguồn nào đã tạo ra nó đầu tiên?
:::

::: check chk:e1-04-why-not-mutation
Vì sao mười allele mới trong đàn con của một con đực được giải thích tốt hơn bằng dòng gene so với bằng đột biến?
:::
