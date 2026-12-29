---
title: Cắt và dán
source: content/G2-molecular-biology/14-genes-that-move/02-cut-and-paste-elements.md
source_hash: "b8336cd3"
translator: agent:g2-ch14
reviewed_by: ""
---

Bốn mươi năm sau những đốm đầu tiên, một phân tử nằm trên bàn thí nghiệm: một đoạn DNA của một cây ngô có Ac trong gene *Wx*. Roger Pohlman, Nina Fedoroff và Joachim Messing đọc trình tự của nó năm 1984 [@pohlman1984]. Trình tự ấy nằm trong một kho lưu trữ công cộng, và ai cũng xem được [@enak01964]. Chúng ta hãy đọc những gì đứng ở hai đầu của đoạn vận động. Đó là nơi nó đã được cắt và nối.

## Hai đầu khớp nhau

Đây là mạch trên, với yếu tố nằm giữa hai vạch đứng:

`5'-CCGCAGCTCATGGAGA | TAGGGATGAAA ... TTTCATCCCTG | CATGGAGATGGTGGAG-3'`

Trước hết hãy nhìn bên trong hai vạch. Yếu tố bắt đầu bằng TAGGGATGAAA. Nó kết thúc bằng TTTCATCCCTG. Hãy viết mạch kia của đầu cuối ấy từ 5' tới 3', và bạn được CAGGGATGAAA. Đó lại là phần bắt đầu, chỉ khác một chữ cái. Vậy mỗi đầu trông như nhau khi bạn đi từ ngoài vào. Một cặp như thế được gọi là [đoạn lặp đảo ngược]{.idx}.

Bây giờ hãy nhìn bên ngoài hai vạch. Bên trái có CATGGAGA, và bên phải lại có CATGGAGA. Tám chữ cái này thuộc về gene *Wx*, và trong một gene không có Ac chúng chỉ có mặt một lần. Hai đầu là thứ yếu tố mang theo. Còn sự lặp lại của tám chữ cái là thứ nó tạo ra khi tới nơi.

Giữa hai đầu là khoảng 4 560 cặp base. Chúng chứa một gene, cho một protein gồm khoảng 840 amino acid [@pohlman1984].

::: definition def:g2-14-transposase (Transposase) {lean="none: a term of biology"}
Một **transposase** là một [[enzyme]] gắn vào hai đầu của một yếu tố di truyền vận động, cắt nó ra khỏi DNA và nối nó vào một nơi mới.
:::

Điều đó giải thích cặp đôi kì lạ ở cây ngô. Năm 1983 Fedoroff, Susan Wessler và Mavis Shure đã so sánh Ac với hai yếu tố Ds. Một Ds là một Ac đã mất khoảng 200 cặp base ở giữa, còn một Ds khác chỉ còn lại 2 000 cặp base [@fedoroff1983]. Cả hai đều thiếu một phần của gene cho transposase, nên không làm ra được enzyme. Nhưng chúng có đủ hai đầu. Nếu một Ac ở đâu đó trong cùng nhân tế bào làm ra enzyme, thì enzyme gắn vào hai đầu của Ds và chuyển cả Ds đi.

::: check chk:g2-14-one-end-lost
Một yếu tố thứ ba có gene transposase nguyên vẹn và đã mất một trong hai đầu. Nó có di chuyển được không? Nó có làm cho một Ds di chuyển được không?
:::

## Bốn bước của một lần di chuyển

@fig:g2-14-cut-and-paste cho thấy một yếu tố trên đường từ nơi này tới nơi khác. Nước thực hiện các vết cắt, và nhóm OH tự do ở mỗi đầu 3' thực hiện các mối nối, như trong những việc khác trên DNA.

::: mechanism mech:g2-14-cut-and-paste (Một đoạn DNA được cắt ra và nối vào nơi khác)
1. *Gắn.* Các bản của transposase gắn vào hai đầu của yếu tố và gắn vào nhau. DNA ở giữa hai đầu thành một vòng.
2. *Cắt ra.* Enzyme cắt cả hai mạch ở mỗi đầu. Yếu tố rời ra, vẫn được enzyme giữ. Chỗ hở mà nó để lại được hệ thống sửa chữa của tế bào nối kín.
3. *Cắt vào.* Ở nơi mới, enzyme cắt hai mạch lệch nhau tám cặp base. Nó nối các đầu 3' của yếu tố với các đầu 5' của vết cắt.
4. *Điền.* Ở mỗi bên, một đoạn tám chữ cái lúc này chỉ có một mạch. Một DNA polymerase điền mạch kia, và một DNA ligase khép những chỗ hở cuối cùng.

::: figure fig:g2-14-cut-and-paste {fig=g2-14-cut-and-paste width=1 alt="Bốn khung. 1, gắn: một chuỗi DNA hai mạch tạo thành một vòng, hai đầu vòng được hai enzyme màu mận giữ. 2, cắt ra: vòng cùng các enzyme đã rời ra, và DNA cũ có một chỗ hở. 3, cắt vào: một đoạn DNA mới bị cắt lệch tám chữ cái, một bên có CATGGAGA ở mạch trên, bên kia có mạch bổ sung của nó, và yếu tố được nối vào giữa. 4, điền: cả hai bên đều có hai mạch, và CATGGAGA đứng ở bên trái và ở bên phải của yếu tố."}
Lần di chuyển qua bốn bước. Các chữ cái là của đích trong gene *Wx* của ngô. Các mạch mới trong khung cuối có màu của DNA mới. Yếu tố được vẽ ngắn hơn thật rất nhiều.
:::
:::

::: definition def:g2-14-target-site-duplication (Đoạn lặp vị trí đích) {lean="none: a term of biology"}
Một **đoạn lặp vị trí đích** là một đoạn ngắn của đích có mặt ở cả hai bên một yếu tố đã chèn vào, vì đích bị cắt lệch và cả hai bên được điền đầy.
:::

Nó là một chữ kí. Ở đâu bạn thấy cùng vài chữ cái ở hai bên một đoạn DNA, thì đoạn ấy có lẽ đã từ nơi khác tới. Độ dài tuỳ theo enzyme: tám đối với Ac và họ hàng của nó. Trong một hệ gene ngô, một cuộc tìm kiếm các đầu đúng kiểu với tám chữ cái lặp lại ở bên ngoài đã thấy 903 yếu tố thuộc loại Ac và Ds [@du2011].

::: example ex:g2-14-read-the-scar (Tìm lại chỗ cũ)
Hãy lấy trình tự ở đầu mục này và tìm xem gene *Wx* đọc thế nào trước khi yếu tố tới.

*Lấy yếu tố ra.* Còn lại CCGCAGCTCATGGAGA rồi tới CATGGAGATGGTGGAG.

*Lấy ra một trong hai bản.* CATGGAGA có mặt hai lần, còn gene vốn chỉ có một lần. Vậy gene cũ đọc là

`5'-CCG CAG CTC ATG GAG ATG GTG GAG-3'`

*Kiểm tra bằng protein.* Chia thành nhóm ba, đây là bản tin cho Pro, Gln, Leu, Met, Glu, Met, Val, Glu. Enzyme do *Wx* làm ra đúng là có tám amino acid này liền nhau. Khi yếu tố nằm trong gene, enzyme không được làm ra, và tinh bột nhuộm nâu đỏ.
:::

## Cái ở lại

Khi rời đi, Ac hoặc Ds thường để lại đoạn lặp của mình trong gene, với một hoặc vài chữ cái bị đổi hoặc mất ở chỗ nối. Đó là [dấu chân]{.idx} của nó. Một dấu chân dài tám chữ cái trong phần mã hoá của một gene làm lệch [[reading-frame>|khung đọc]], nên gene vẫn hỏng. Một dấu chân dài sáu chữ cái thêm hai amino acid, và protein có thể vẫn làm việc. McClintock đã thấy cả hai kiểu trên hạt: một số đốm lấy lại màu sẫm, số khác có sắc nhạt hơn [@mcclintock1953].

Vậy cắt và dán không sạch. Một yếu tố đã rời đi vẫn đọc được qua vết sẹo của nó. Bạn sẽ dùng điều đó trong một bài tập.

## Cắt và dán làm sao tạo thêm được?

Một tệp mà bạn cắt từ thư mục này và dán vào thư mục khác thì vẫn là một tệp. Vậy vì sao ngô có hàng trăm yếu tố như thế? Một câu trả lời nằm ở thời điểm di chuyển. Jychian Chen, Irwin Greenblatt và Stephen Dellaporta theo dõi từng lần di chuyển của Ac ở lớp vỏ có màu của hạt ngô. Phần lớn Ac di chuyển trong lúc nhiễm sắc thể đang được sao chép hoặc ngay sau đó [@chen1992].

::: example ex:g2-14-two-become-three (Một cái chuyển đi, và có thêm một cái)
Một nhiễm sắc thể có một Ac đã được sao chép ở chỗ Ac nằm. Hai tế bào con nhận bao nhiêu Ac, nếu một trong hai bản bây giờ chuyển tới một đoạn DNA còn chưa được sao chép?

*Trước khi chuyển.* Hai bản, mỗi bản trên một trong hai nhiễm sắc tử chị em: 2.

*Lần chuyển.* Một bản rời chỗ và rơi vào phần DNA chưa được sao chép: vẫn là 2.

*Sau khi phần còn lại được sao chép.* Bản đã chuyển được sao cùng với chỗ mới của nó, nên tính hai lần. Bản ở lại tính một lần: $1 + 2 = 3$.

Nếu không có lần chuyển thì sẽ là 2. Enzyme chỉ cắt và dán. Bản thêm là do việc sao chép bình thường của tế bào tạo ra.
:::

Chuyện này không phải lần nào cũng xảy ra. Tính trung bình qua nhiều lần di chuyển, số bản tăng chậm, và các yếu tố cũng bị mất đi. Ở tế bào thực vật hay động vật, các yếu tố cắt và dán là phổ biến, nhưng phần lớn các hệ gene lại đầy một loại khác (@sec:copy-and-paste-elements).

## Vi khuẩn cũng có

Ở *Escherichia coli*, một số đột biến tìm thấy cuối những năm 1960 không theo quy tắc nào. Chúng làm hỏng một gene và mọi gene đứng sau nó trong cùng operon, và thỉnh thoảng chúng trở lại bình thường. Năm 1969 James Shapiro chứng tỏ rằng những thể đột biến như thế có thêm DNA trong gene [@shapiro1969]. Những đoạn ấy được gọi là trình tự chèn. Chúng ngắn và mang gần như không gì khác ngoài một transposase và hai đầu.

Hai trình tự chèn có thể di chuyển như một khối, cùng với thứ nằm giữa chúng. Nếu thứ ấy là một gene chống lại một kháng sinh, thì gene cũng đi theo, từ nhiễm sắc thể sang [[plasmid|plasmid]], rồi cùng plasmid đi từ tế bào này sang tế bào khác. Đó là một trong những cách mà tính kháng thuốc lan ra ở vi khuẩn, và là một lí do để dành kháng sinh cho những trường hợp cần tới chúng [@griffiths2020].

## Một cú nhảy trên giấy

::: lab lab:g2-14-paper-jump (Vết cắt nào để lại chữ kí?) {kind=home kit=kitchen hazard=1 minutes=50 replicates=5 people=none adult=false control="năm đích được cắt thẳng thay vì cắt lệch"}
*Câu hỏi.* Sự lặp lại ở hai bên một yếu tố đến từ yếu tố, hay từ cách cắt đích?

*Dự đoán của bạn.* Bạn sẽ đặt cùng một yếu tố vào mười đích, năm đích cắt lệch và năm đích cắt thẳng. Với mỗi loại, hãy ghi bao nhiêu chữ cái sẽ lặp lại ở hai bên.

::: safety
Kéo: cắt theo hướng xa các ngón tay, và dùng kéo đầu tròn nếu có trẻ em cùng làm. Giấy thì bỏ vào thùng giấy.
:::

*Bạn cần.* Giấy kẻ ô, kéo, băng dính trong, bút chì, bút đỏ và một đồng xu.

*Các bước.*

1. Làm mười đích. Mỗi đích là một dải gồm hai hàng 16 ô. Điền hàng trên bằng cách tung đồng xu hai lần cho mỗi chữ cái: ngửa ngửa là A, ngửa sấp là C, sấp ngửa là G, sấp sấp là T. Viết chữ cái bắt cặp với nó vào hàng dưới. Ghi 5' và 3' ở các đầu.
2. Làm mười yếu tố. Mỗi yếu tố là một dải gồm hai hàng sáu ô, tô đỏ, có đánh dấu hai đầu.
3. Cho các đích vào một cái túi, rút năm cái và ghi S (cắt lệch) lên chúng. Năm cái còn lại ghi I (cắt thẳng).
4. Với S: cắt mạch trên sau chữ cái thứ 6 và mạch dưới sau chữ cái thứ 10. Ở giữa hai chỗ ấy hãy cắt dọc theo đường kẻ giữa hai hàng. Kéo hai nửa ra. Mỗi nửa lúc này có bốn chữ cái không có bạn bắt cặp.
5. Dán một yếu tố vào giữa hai nửa sao cho hai hàng của nó gặp hai hàng của đích. Ở mỗi bên có bốn ô trống. Dùng bút đỏ điền chữ cái bắt cặp đúng vào đó.
6. Với I: cắt cả hai mạch sau chữ cái thứ 8 rồi dán yếu tố vào.
7. Đọc hàng trên của mỗi dải. Những chữ cái nào đứng sát bên trái yếu tố rồi lại đứng sát bên phải nó, theo cùng thứ tự? Hãy tìm đoạn lặp dài nhất như thế.

*Bảng của bạn.* Mỗi dải một dòng: số, S hoặc I, các chữ cái bên trái, các chữ cái bên phải, độ dài đoạn lặp.

*Làm gì với các con số.* Viết năm độ dài của mỗi loại thành một hàng rồi so sánh. Với vết cắt lệch bốn, mỗi dải S phải có một đoạn lặp ít nhất bốn chữ cái. Với I, hãy đếm xem bao nhiêu dải không có đoạn lặp nào.

*Điều có thể sai.* Một đoạn lặp có thể do ngẫu nhiên. Sau một vết cắt thẳng, một chữ cái lặp lại ở 1 trên 4 dải, và bốn chữ cái ở 1 trên 256 dải. Vậy một đoạn lặp dài một chữ cái chẳng nói lên gì. Nếu một dải S không có đoạn lặp, hãy tìm một chữ cái bắt cặp sai trong các ô đã điền.

*Dọn dẹp.* Nhặt các mẩu giấy và băng dính.

*Làm gì tiếp.* Cắt một yếu tố ra lần nữa sao cho cả hai đoạn lặp ở lại trong đích, rồi đọc dấu chân. Đích đã thêm bao nhiêu chữ cái? Cách đọc theo nhóm ba có còn như trước không?

Chúng tôi chưa thử thí nghiệm này bằng bộ dụng cụ của mình. Quy tắc là quy tắc của các enzyme, còn phiên bản trên giấy là của chúng tôi.
:::

::: check chk:g2-14-signature-length
Một đoạn DNA trong một gene của ruồi có các chữ cái GTCTAGAC ở bên trái và ở bên phải. Một đồng nghiệp nói rằng tám chữ cái ấy là hai đầu của yếu tố. Bạn nhìn vào đâu để quyết định?
:::

::: check chk:g2-14-late-move
Ở một cây, Ac di chuyển trong một tế bào rất lâu sau khi các nhiễm sắc thể của nó đã được sao chép, và rơi vào một nhiễm sắc thể khác. Có bao nhiêu Ac sau lần di chuyển ấy, và sau vòng sao chép kế tiếp?
:::
