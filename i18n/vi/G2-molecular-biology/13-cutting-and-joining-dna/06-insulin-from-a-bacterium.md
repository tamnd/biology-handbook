---
title: Insulin từ một vi khuẩn
source: content/G2-molecular-biology/13-cutting-and-joining-dna/06-insulin-from-a-bacterium.md
source_hash: "330d8bfe"
translator: agent:g2-ch13
reviewed_by: ""
---

Năm 1923, cần khoảng 10 000 pound tuyến lấy từ động vật, chừng 4 500 kg, để làm ra một pound insulin [@nsfinsulin]. Các tuyến ấy đến từ lò mổ, từ lợn và bò. Hormone của những động vật này giúp được người, vì nó chỉ khác của chúng ta ở vài amino acid (Tập M1, Chương 3). Nhưng liệu có đủ cho mọi người cần nó không, và được bao lâu? Và có được chính hormone của người chẳng phải tốt hơn sao?

Năm 1975, con đường có vẻ đã mở: đặt gene người vào một plasmid và để vi khuẩn làm việc. Phải mất thêm bảy năm nữa, và gene chỉ là phần nhỏ của nỗi khó khăn.

## Ba vấn đề

*RNA thông tin quá dài.* Gene insulin của người có intron, và *E. coli* không cắt bỏ được chúng (Chương 6, Hoàn thiện RNA). Hơn nữa, ribosome không làm ra insulin. Nó làm ra một chuỗi dài hơn, *proinsulin*, và một enzyme của tuyến cắt bỏ khúc giữa. Còn lại là hai chuỗi ngắn, A có 21 amino acid và B có 30, giữ với nhau bằng [[disulfide-bond|liên kết disulfide]]. Vi khuẩn không có enzyme như thế.

*Tín hiệu là của kẻ lạ.* Một gene từ tế bào người có promoter không hợp với *E. coli*, và trong RNA thông tin của nó không có gì để ribosome của vi khuẩn bám vào.

*Chuỗi quá ngắn.* Tế bào phân giải những chuỗi ngắn và lỏng lẻo.

Hai nhóm, ở San Francisco và ở Harvard, đi tới gene qua RNA thông tin: họ lấy RNA của tế bào chuột cống và sao chép nó thành DNA. Một nhóm thứ ba đi một con đường nghe như điên rồ. Họ tự viết lấy gene.

## Một gene làm trong bình

Mã di truyền cho biết codon nào ứng với amino acid nào. Vậy nếu bạn biết chuỗi protein, bạn viết được một DNA cho nó. Frederick Sanger đã đọc các chuỗi của insulin từ hai mươi năm trước (Tập M1, Chương 3). Bạn không cần tế bào người nào.

::: example ex:g2-13-many-genes-for-one-chain (Bao nhiêu gene ứng với một chuỗi?)
Chuỗi A bắt đầu bằng G, I, V, E: glycine, isoleucine, valine, glutamic acid. Bảng mã có 4, 3, 4 và 2 codon cho chúng. Vậy bốn amino acid này viết được theo $4 \times 3 \times 4 \times 2 = 96$ cách.

Với cả 21 amino acid của chuỗi A, tích là khoảng $3.1 \times 10^{9}$, và với 30 amino acid của chuỗi B, tích là khoảng $8.0 \times 10^{14}$. DNA nào trong số đó cũng cho cùng một chuỗi. Các nhà hoá học được chọn. Họ lấy những codon mà *E. coli* hay dùng.
:::

Keiichi Itakura, Arthur Riggs, Roberto Crea và cộng sự ở bệnh viện City of Hope tại California thử cách này trước với một hormone nhỏ, somatostatin, có 14 amino acid. Họ làm việc cùng Boyer và cùng một công ti mới, Genentech. Năm 1977, lần đầu tiên một gene làm trong bình cho một sản phẩm hoạt động được trong một tế bào [@itakura1977].

Sau đó David Goeddel, Dennis Kleid và các tác giả khác làm ra hai chuỗi của insulin người theo cùng cách ấy. Bài báo của họ ra tháng 1 năm 1979 [@goeddel1979]. @fig:g2-13-insulin cho thấy kế hoạch.

::: mechanism mech:g2-13-insulin (Từ hai vòng tới một hormone)
1. Hai gene được làm từ các nucleotide, một cho chuỗi A và một cho chuỗi B. Mỗi gene có thêm ở phía trước một codon cho methionine.
2. Mỗi gene vào pBR322, phía sau phần đầu của gene *lacZ* cùng promoter của nó. Nhờ vậy các tín hiệu của vi khuẩn cũng làm gene lạ được đọc. Mỗi vòng vào một chủng riêng.
3. Tế bào làm ra một protein dài: beta-galactosidase, rồi methionine, rồi chuỗi của người. Phần trước dài che chở chuỗi ngắn khỏi các enzyme của tế bào.
4. Tế bào được phá vỡ. Một hoá chất chỉ cắt chuỗi ở phía sau methionine giải phóng chuỗi của người.
5. Hai chuỗi được tinh sạch, trộn lại và cho gặp không khí. Các nguyên tử sulfur tìm được bạn, và một phần các chuỗi trở thành insulin.

::: figure fig:g2-13-insulin {fig=g2-13-insulin width=1 alt="Phía trên, hai tế bào hai đầu tròn. Tế bào bên trái chứa một vòng có đoạn xanh, gene của chuỗi A, và tế bào bên phải chứa một vòng có đoạn cam, gene của chuỗi B. Từ mỗi tế bào có một mũi tên đi xuống, với các chữ phá tế bào, cắt rời chuỗi, tinh sạch, trộn. Phía dưới, chuỗi A là một hàng 21 hạt xanh có chữ, và chuỗi B là một hàng 30 hạt cam. Hai đường đỏ nối hai hàng, và một đường đỏ thứ ba nối hai hạt bên trong chuỗi A. Các vòng tròn có số từ 1 đến 5 đánh dấu các bước."}
Hai chủng, hai chuỗi, một hormone. Màu lục trong các tế bào là beta-galactosidase và gene của nó. Các chữ ở dưới là amino acid của insulin người, và các đường đỏ là ba cầu sulfur của nó. Các con số là các bước. Đây là hình vẽ và không theo tỉ lệ.
:::
:::

Bước 4 thành công nhờ một món quà của trình tự. Hoá chất ấy, cyanogen bromide, cắt phía sau *mọi* methionine. Hãy dò theo hai chuỗi trong hình để tìm một chữ M. Không có chữ nào [@riggs2021]. Vì thế hormone ra nguyên vẹn, còn beta-galactosidase vỡ thành nhiều đoạn.

::: check chk:g2-13-methionine
Giả sử một hormone có một methionine ở vị trí 7 trong 25 amino acid của nó. Bước 4 sẽ cho gì? Hãy nêu một cách khác để cắt bỏ phần trước.
:::

## Có đúng là nó không?

Một tế bào được giao việc làm insulin, và một dịch chiết trông có vẻ đúng, chưa phải là chứng cứ.

::: evidence ev:g2-13-real-insulin (Insulin, qua ba phép thử)
*Câu hỏi.* Hai chuỗi từ vi khuẩn có ghép thành insulin không?

*Phương pháp.* Goeddel và cộng sự tinh sạch các chuỗi, mở mọi cầu sulfur, trộn chúng lại và để các cầu mới hình thành. Để tìm insulin, họ dùng phép thử miễn dịch phóng xạ: kháng thể chống insulin gắn vào nó, và một dấu phóng xạ cho biết có bao nhiêu [@goeddel1979].

*Đối chứng.* Xem phép thử cho gì khi các chuỗi chưa ghép. Chúng tôi chỉ đọc phần tóm tắt, nên không nói được bài báo nêu những đối chứng nào. Một đối chứng tốt là riêng chuỗi A và riêng chuỗi B, xử lí theo cùng cách.

*Kết quả.* Các kháng thể tìm thấy insulin sau khi các chuỗi được trộn và ghép.

*Loại trừ.* Rằng vi khuẩn lần nào cũng phân giải những chuỗi ngắn như thế, hoặc rằng các chuỗi từ vi khuẩn không cuộn được thành hormone.

*Còn bỏ ngỏ.* Nó có hoạt động trong cơ thể không, và nó có đủ tinh sạch không. Năm 1980, sản phẩm được đưa cho những người tình nguyện khoẻ mạnh, và đường huyết của họ giảm như với insulin của lợn [@keen1980].
:::

Hai chuỗi có sáu nguyên tử sulfur, và chúng ghép đôi được theo nhiều cách. Trong những lần thử đầu, nhiều nhất 20 phần trăm các chuỗi trở thành insulin đúng [@riggs2021]. Lúc đầu, lượng tế bào làm ra cũng quá thấp. Một promoter tốt hơn và một phần trước ngắn hơn đã giúp được.

Từ một miligam tới một loại thuốc là đường dài. Công ti Eli Lilly, một nhà sản xuất lớn về insulin động vật, nuôi vi khuẩn trong những bồn lớn và tinh sạch sản phẩm [@johnson1983]. Tháng 10 năm 1982, insulin người từ *E. coli* được phê duyệt ở Hoa Kỳ, thuốc protein đầu tiên làm bằng DNA tái tổ hợp [@riggs2021].

## Cái gì mới, và cái gì không

Hormone thì không mới. Người cần insulin trước đó đã có nó từ động vật, và nó có tác dụng. Cái mới là *nguồn*. Một bồn vi khuẩn có thể làm lớn thêm, còn một đàn lợn thì không thể làm lớn thêm chỉ vì các tuyến của nó. Cũng mới là việc một protein hiếm trong cơ thể người, và hiếm ở động vật, nay có thể được làm ra.

Các quy tắc sau Asilomar cũng là một phần của câu chuyện này. Chúng đòi hỏi những phòng đặc biệt cho việc tách dòng gene hormone của thú, và điều này làm chậm hai nhóm dùng tế bào chuột cống [@riggs2021]. Nó có quyết định cuộc đua hay không thì không ai nói được.
