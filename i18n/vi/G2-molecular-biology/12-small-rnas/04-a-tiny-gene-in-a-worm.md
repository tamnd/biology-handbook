---
title: Một gene bé xíu ở một con giun
source: content/G2-molecular-biology/12-small-rnas/04-a-tiny-gene-in-a-worm.md
source_hash: "2145528c"
translator: agent:g2-ch12
reviewed_by: ""
---

Từ lâu trước chuyện dã yên thảo, đã có một con giun không lớn được. Nó thuộc bộ sưu tập đầu tiên gồm các thể đột biến của *Caenorhabditis elegans*. Khi đã trưởng thành, nó vẫn có da như ấu trùng và không có lỗ để đẻ trứng, nên trứng dồn đống trong thân [@nobel2024background]. Thể đột biến ấy được gọi là *lin-4*.

Một con giun tròn lớn lên qua bốn giai đoạn ấu trùng, và mỗi giai đoạn có một chương trình phân chia tế bào riêng (@fig:g2-12-worm-stages). Con giun thiếu *lin-4* chạy đi chạy lại chương trình thứ nhất. Năm 1984, Victor Ambros và Robert Horvitz mô tả hình ảnh trong gương của nó: những con giun thiếu gene *lin-14* bỏ qua chương trình thứ nhất và bắt đầu ngay bằng chương trình thứ hai [@ambros1984]. Một thể đột biến thì muộn, thể kia thì sớm.

::: figure fig:g2-12-worm-stages {fig=g2-12-worm-stages width=1 alt="Một bảng gồm các ô. Phía trên, năm con giun lớn dần từ trái sang phải, bốn giai đoạn ấu trùng và thời gian sau đó. Hàng 1, giun thường: các chương trình 1, 2, 3, 4 và trưởng thành, với một chấm màu mận chỉ protein LIN-14 chỉ ở ô đầu. Hàng 2, thiếu lin-4: chương trình 1 ở cả năm ô, ô nào cũng có chấm. Hàng 3, thiếu lin-14: các chương trình 2, 3, 4, trưởng thành, trưởng thành, không có chấm nào."}
Các tế bào da chạy chương trình nào ở mỗi giai đoạn, đã giản lược nhiều. Protein LIN-14 là dấu hiệu của "giai đoạn thứ nhất".
:::

## Một protein phải ra đi

LIN-14 là một protein. Nó có mặt ở giai đoạn thứ nhất, và tới giai đoạn thứ hai thì gần như không còn [@ruvkun1989; @nobel2024background]. Ở giun thiếu *lin-4*, nó ở lại. Vậy việc bình thường của *lin-4* là làm cho LIN-14 ra đi đúng lúc. Ở một con giun thiếu *lin-14*, *lin-4* có hoạt động hay không cũng không khác gì, nghĩa là *lin-4* tác động qua *lin-14*.

Còn một phát hiện nữa chỉ ra chỗ tác động. Một số thể đột biến hiếm có quá nhiều LIN-14 vì gene *lin-14* của chúng mất một đoạn. Đoạn bị mất nằm sau [[stop-codon|codon dừng]], ở phần cuối bản tin mà không ribosome nào dịch mã. Phần này gọi là *vùng 3' không dịch mã*. Ở những con giun ấy, bản tin có mặt như thường, nhưng nó cho quá nhiều protein [@wightman1993].

Vậy đâu đó trong phần cuối này của bản tin có một chỗ mà *lin-4* bám vào. *lin-4* là loại vật gì?

## Gene không chịu cho ra protein

Rosalind Lee và Rhonda Feinbaum, trong phòng thí nghiệm của Ambros, bắt tay tìm gene ấy. Họ đưa những đoạn DNA của giun bình thường vào các thể đột biến, và tìm đoạn nhỏ nhất vẫn làm chúng lành. Họ xuống đến 693 cặp chữ, đủ chỗ cho một protein nhỏ [@lee1993].

::: evidence ev:g2-12-no-protein (lin-4 có làm ra protein không?)
*Câu hỏi.* Sản phẩm của *lin-4* có phải là một protein, như gần mọi gene đã biết vào năm 1992?

*Tiên đoán.* Nếu là protein, thì trong đoạn ấy có một [[reading-frame>|khung đọc]] mở, khung ấy giống nhau ở những loài giun họ hàng, và làm lệch khung sẽ phá hỏng gene.

*Phương pháp.* Đoạn ấy được đọc ở bốn loài *Caenorhabditis*. Trong đoạn của *C. elegans*, các khung đọc có thể có bị cố ý làm hỏng, rồi những đoạn đã đổi được đưa vào các thể đột biến *lin-4*. Các tác giả dò trong RNA của giun mọi thứ khớp với đoạn này [@lee1993].

*Đối chứng.* Đoạn không đổi, đoạn vẫn làm các thể đột biến lành.

*Kết quả.* Các khung đọc hỏng có tác dụng tốt như khung nguyên. Không khung đọc nào chung cho cả bốn loài. Việc dò RNA cho hai RNA nhỏ: một dài khoảng 61 chữ, và một dài 22 chữ.

*Loại trừ.* Rằng sản phẩm là một protein. Khung hỏng thì cho protein hỏng, và đoạn ấy đáng lẽ phải mất tác dụng.

*Còn bỏ ngỏ.* Thí nghiệm không nói một vật dài 22 chữ làm được gì.
:::

Hai RNA này là cùng một câu chuyện. RNA dài hơn gập lại trên chính nó, vì hai nửa của nó bắt cặp với nhau. Hình dạng ấy gọi là *cái kẹp tóc* (@fig:g2-12-lin-4-hairpin). RNA ngắn hơn được cắt ra từ đó.

::: figure fig:g2-12-lin-4-hairpin {fig=g2-12-lin-4-hairpin width=1 alt="Khung a: một mạch RNA gập lại trên chính nó, hai hàng chữ nối nhau bằng những vạch ngắn, với một vòng tròn ở bên phải. Ở hàng trên, 21 chữ có màu là lin-4. Hai đường đứt nét đứng phía trên hai đầu của lin-4. Khung b: lin-4 nằm dưới một đoạn của bản tin lin-14. Các chữ 1 đến 8 của lin-4 bắt cặp ở bên phải, các chữ 17 đến 21 bắt cặp ở bên trái, và các chữ ở giữa phình ra."}
(a) Phần trong của cái kẹp tóc có chứa *lin-4*, với các chữ lấy từ bản ghi công khai [@kozomara2019]. Các chữ có màu là RNA nhỏ. Cách gập ở đây là cách mà phép đếm năng lượng cặp của chính chúng tôi cho là tốt nhất. (b) Một trong những chỗ ở phần cuối bản tin *lin-14*, và một cách mà *lin-4* có thể bắt cặp với nó.
:::

## Hai tờ giấy

Đến năm 1992, Ambros đã có các chữ của *lin-4*. Gary Ruvkun, ở một phòng thí nghiệm khác tại Boston, có các chữ của phần cuối *lin-14*, và biết rằng có một thứ đậu xuống đó. Tối ngày 11 tháng 6 năm 1992, hai người gửi cho nhau trình tự của mình. Mỗi người nhìn hai tờ giấy, và mỗi người thấy cùng một điều [@nobel2024background].

RNA nhỏ của *lin-4* khớp với phần cuối của bản tin *lin-14*. Nó khớp ở bảy chỗ, và không chỗ nào khớp trọn vẹn. Hai bài báo ra cạnh nhau vào tháng 12 năm 1993 [@lee1993; @wightman1993].

::: evidence ev:g2-12-lin-14-end (Riêng phần cuối bản tin có đủ không?)
*Câu hỏi.* Bảy chỗ ấy có làm LIN-14 giảm xuống không, hay chúng chỉ trông giống những chỗ đậu?

*Phương pháp.* Bruce Wightman, Ilho Ha và Ruvkun lấy một gene mà protein của nó nhuộm được màu xanh lam, và cho bản tin của nó phần cuối của *lin-14*. Gene ấy được đưa vào giun có *lin-4* và giun không có *lin-4* [@wightman1993].

*Đối chứng.* Cùng gene ấy với một phần cuối bình thường. Phần cuối của *lin-14* từ một loài giun thứ hai, *Caenorhabditis briggsae*.

*Kết quả.* Với phần cuối của *lin-14*, protein màu xanh lam có mặt ở ấu trùng nhỏ và mất đi ở ấu trùng lớn hơn, giống như LIN-14. Điều này cần *lin-4*. Với phần cuối bình thường thì nó ở lại. Bảy chỗ ấy hầu như không đổi giữa hai loài, trong khi các chữ quanh chúng thì đổi.

*Loại trừ.* Rằng cần đến phần còn lại của gene *lin-14*. Riêng phần cuối đã là một địa chỉ mà *lin-4* đọc được.

*Còn bỏ ngỏ.* Lượng bản tin *lin-14* gần như giữ nguyên trong khi protein mất đi. Vậy đây không phải vết cắt gọn của một siRNA. Ta sẽ nói tới điều này ở mục sau.
:::

## Bảy năm lặng lẽ

Xem ra không con vật nào khác có *lin-4*, và phần lớn mọi người coi nó là chuyện lạ của một con giun. Rồi năm 2000, Brenda Reinhart, Ruvkun và cộng sự tìm thấy một gene thứ hai như thế ở cùng con giun, *let-7*. RNA của nó có 21 hoặc 22 chữ, và nó chuyển chương trình ấu trùng cuối cùng sang chương trình trưởng thành [@reinhart2000].

Lần này họ nhìn xa hơn. Amy Pasquinelli và cộng sự dò các chữ của *let-7* trong RNA của những con vật khác [@pasquinelli2000]. Họ thấy nó ở người và các động vật có xương sống khác, ở hải tiêu, ở thân mềm, ở giun đốt, ở ruồi. Họ không thấy nó ở nấm men, ở vi khuẩn, ở một loài cây, ở sứa hay ở bọt biển.

Một trình tự giữ nguyên hơn năm trăm triệu năm thì làm một việc mà chữ nào cũng có giá trị. Trong vòng một năm, một số nhóm đã đọc các RNA nhỏ của giun, ruồi và người, và thấy có đến hàng chục [@bartel2018]. Chúng được đặt tên.

::: definition def:g2-12-microrna (MicroRNA) {lean="none: a term of biology"}
Một **microRNA** là một RNA dài khoảng 22 chữ được cắt ra từ một cái kẹp tóc. Tế bào làm ra cái kẹp tóc từ một gene của chính nó. MicroRNA dẫn một protein Argonaute tới những bản tin bắt cặp với nó, thường chỉ bằng một phần các chữ của nó.
:::

Và ở đây hai con đường gặp nhau. Năm 2001, Alla Grishok, Mello, Ruvkun và cộng sự hỏi con giun cần những gene nào để làm ra *lin-4* và *let-7*. Đó là Dicer và hai gene thuộc họ Argonaute [@grishok2001]. Bộ máy bảo vệ con giun trước những mạch kép lạ cũng chạy cuốn lịch của nó.

Ở động vật, đường đi của một microRNA có thêm một trạm. Trong nhân, một enzyme tên là Drosha cắt cái kẹp tóc dài khoảng 70 chữ ra khỏi bản chép đầu tiên dài hơn. Cái kẹp tóc đi ra tế bào chất, và ở đó Dicer cắt bỏ cái vòng [@bartel2018].

::: check chk:g2-12-late-or-early
Một con giun thiếu cả *lin-4* lẫn *lin-14*. Nó trông giống thể đột biến muộn hay thể đột biến sớm? Hãy dùng @fig:g2-12-worm-stages.
:::

::: check chk:g2-12-not-a-start
Có người nói: "*lin-4* không thể là gene, vì nó không làm ra protein". Hãy trả lời bằng hai câu, và nêu một RNA khác trong tập này hoạt động mà không được dịch mã.
:::
