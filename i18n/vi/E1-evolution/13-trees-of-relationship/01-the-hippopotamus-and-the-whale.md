---
title: Họ hàng gần nhất của hà mã
source: content/E1-evolution/13-trees-of-relationship/01-the-hippopotamus-and-the-whale.md
source_hash: b7512de0
translator: agent:e1-ch13
reviewed_by: ""
---

Hãy xếp năm loài thú thành một hàng: lạc đà, lợn, bò, hà mã và cá voi. Bốn con đầu đi bằng guốc hoặc bằng móng rộng, với một số chẵn ngón chân đỡ trọng lượng. Người ta gọi chúng là thú guốc chẵn. Cá voi thì không có bàn chân nào cả. Nếu phải loại một trong năm con vì nó lạc loài, bạn sẽ loại cá voi.

Năm 1996, John Gatesy và cộng sự đọc hai gene mã hoá protein sữa ở những loài thú ấy và ở cá voi. Các gene của hà mã gần với gene của cá voi hơn là với gene của bất cứ con vật có guốc nào khác. Các tác giả viết thẳng rằng những hoá thạch biết được khi đó không khớp với kết quả này [@gatesy1996]. Vậy là có một khẳng định rõ ràng, và có lí do chính đáng để nghi ngờ nó. Trước khi theo dõi phép thử, ta cần hình vẽ mà người ta dùng để viết ra một khẳng định như thế.

## Các phần của một cây

@fig:e1-13-read-a-tree chính là hình vẽ ấy. Hãy đọc từ dưới lên, theo chiều thời gian.

::: figure fig:e1-13-read-a-tree {fig=e1-13-read-a-tree width=1 alt="Cây của năm loài thú đang sống. Các ngọn ở trên cùng là lạc đà, lợn, bò, hà mã và cá voi, mỗi ngọn có một hình vẽ nhỏ. Một mũi tên bên trái chỉ thời gian, từ quá khứ ở dưới đến hôm nay ở trên. Từ gốc ở dưới, dòng lạc đà tách ra trước, rồi đến dòng lợn, rồi dòng bò, và cuối cùng dòng hà mã và dòng cá voi chia tay ở nút trẻ nhất. Các nhãn chỉ vào một ngọn, một nhánh, một nút và gốc. Nút của hà mã và cá voi được đánh dấu bằng một vòng tròn, còn nút cổ hơn nối với lợn được đánh dấu bằng một hình vuông."}
Cây của năm loài thú đang sống, theo [@nikaido1999]. Vòng tròn đánh dấu tổ tiên chung gần đây nhất của hà mã và cá voi. Hình vuông đánh dấu tổ tiên chung gần đây nhất của hà mã và lợn. Hình vuông cổ hơn. Độ dài các đường cho biết thứ tự của các sự kiện chứ không cho biết số năm.
:::

1. Các *ngọn* là những loài đang sống mà ta so sánh. Cả năm loài đều sống hôm nay, nên cả năm đứng ở cùng một độ cao.
2. Một *nhánh* là một dòng con cháu: một quần thể, con của nó, con của con nó, và cứ thế theo thời gian. Hàng nghìn thế hệ nằm gọn trong một đoạn đường ngắn.
3. Một *nút* là nơi một dòng trở thành hai. Bạn đã biết sự kiện này từ Chương 12. Một loài có hai nhóm quần thể ngày càng ít trộn lẫn với nhau. Nút đại diện cho loài tổ tiên ấy.
4. *Gốc* là dòng cổ nhất trong hình. Nó dẫn đến [[common-ancestor>|tổ tiên chung]] của tất cả các ngọn.

Các nhà sinh học gọi hình vẽ này là [[phylogenetic-tree>|cây phát sinh chủng loại]]. Nó là một khẳng định về quá khứ, dựng nên từ các loài đang sống. Chưa ai thấy những tổ tiên ở các nút, và cây không nói chúng trông ra sao.

## "Gần hơn" nghĩa là gì

Bây giờ hãy đặt một ngón tay lên hà mã và một ngón khác lên cá voi. Đưa cả hai đi xuống theo các đường cho đến khi chúng gặp nhau. Chúng gặp nhau ở vòng tròn. Hãy làm như thế với hà mã và lợn. Bạn đi qua vòng tròn rồi xuống tiếp đến hình vuông.

Tổ tiên ở vòng tròn sống muộn hơn tổ tiên ở hình vuông. Vậy hà mã và cá voi có chung một đoạn lịch sử, từ hình vuông đến vòng tròn, mà lợn không có phần. Đó là toàn bộ ý nghĩa của "họ hàng gần hơn". Bạn dùng cùng quy tắc ấy trong gia đình mình. Chị gái gần với bạn hơn người chị họ, vì tổ tiên mà bạn có chung với chị gái là cha mẹ. Tổ tiên mà bạn có chung với người chị họ là ông bà, lùi thêm một bước nữa.

::: definition def:e1-13-nearer-relative (Họ hàng gần hơn) {lean="none: a term of biology, read from a tree with a root"}
Lấy ba loài $A$, $B$ và $C$. Loài $B$ là *họ hàng gần hơn* của $A$ so với $C$, khi tổ tiên cuối cùng mà $A$ có chung với $B$ là con cháu của tổ tiên cuối cùng mà $A$ có chung với $C$.
:::

Ba điều trông có vẻ quan trọng lại không có vai trò gì trong quy tắc này. *Sự giống nhau* của các con vật không được tính: hà mã và lợn trông giống nhau, mà cây lại nói khác. *Vị trí trong hàng* không được tính, như mục sau sẽ cho thấy. Và *số nút* giữa hai ngọn cũng không được tính. Nếu ai đó thêm ba loài hươu vào cạnh con bò, cây có thêm ba nút. Lịch sử của lợn vẫn như trước.

::: example ex:e1-13-cow-question (Bò gần với lợn hơn hay với cá voi hơn?)
Lợn và bò đều có guốc và đều sống ở trang trại. Hãy đặt các ngón tay lên bò và cá voi: chúng gặp nhau ở nút phía trên hình vuông. Hãy đặt chúng lên bò và lợn: chúng gặp nhau ở hình vuông. Nút thứ nhất muộn hơn. Vậy bò là họ hàng gần hơn của cá voi so với lợn.

Bây giờ hãy hỏi từ phía con lợn. Nó gần với bò hơn hay với cá voi hơn? Lợn và bò gặp nhau ở hình vuông, và lợn và cá voi cũng gặp nhau ở hình vuông. Đó là cùng một tổ tiên, nên lợn có quan hệ gần như nhau với cả hai.
:::

## Làm sao ta biết?

Khẳng định năm 1996 cần một loại bằng chứng khác. Trong hệ gene của chúng ta có những đoạn DNA ngắn tự tạo ra bản sao của mình. Một bản sao mới rơi vào một nơi khác trong hệ gene, và từ đó nó được truyền xuống như mọi đoạn khác. Một hệ gene có hàng tỉ vị trí. Hầu như không bao giờ hai dòng tình cờ nhận được một bản sao ở cùng một chỗ.

::: evidence ev:e1-13-jumping-dna (Các bản sao ở cùng một chỗ có nối cá voi với hà mã không?)
*Câu hỏi.* Nếu cá voi và hà mã có chung những tổ tiên mà lợn, bò và lạc đà không có, thì phải có những bản sao chỉ hai con vật này có, ở cùng những chỗ. Có những bản sao như thế không?

*Phương pháp.* Masato Nikaido, Alejandro Rooney và Norihiro Okada xem những chỗ trong hệ gene mà một số thú guốc chẵn hoặc cá voi có một bản sao như thế [@nikaido1999]. Họ thêm mười chỗ mới vào những chỗ của một nghiên cứu trước. Với mỗi chỗ, họ hỏi những con vật nào có bản sao.

*Đối chứng.* Những con vật mà chỗ ấy còn trống. Chúng cho thấy chỗ ấy ra sao trước khi bản sao đến, nên một chỗ đã có bản sao là trạng thái mới.

*Kết quả.* Những bản sao ở các chỗ chung nối cá voi với hà mã. Những bản sao khác nối hai con này với bò và họ hàng của bò. Lợn có chung bản sao với lợn cỏ peccary, những con vật giống lợn ở châu Mĩ, chứ không với hà mã. Lạc đà tách ra trước tiên.

*Loại trừ.* Khả năng các gene sữa giống nhau do chọn lọc đối với sữa. Các bản sao nằm ở những chỗ khác và không liên quan gì đến sữa hay đến đời sống dưới nước.

*Còn bỏ ngỏ.* Những bản sao như thế cho biết thứ tự của các nhánh chứ không cho biết niên đại. Thứ tự của những nhánh cổ nhất vẫn đang được kiểm tra: một số bộ dữ liệu đặt lợn trước lạc đà [@hassanin2012].
:::

Năm 2001, xương trả lời. Philip Gingerich và cộng sự mô tả hai loài cá voi cổ trong đá ở Pakistan, khoảng 47 triệu năm tuổi. *Artiocetus* và *Rodhocetus* vẫn còn cổ chân. Hai trong số các xương cổ chân có hình dạng mà thú guốc chẵn có và các loài thú khác không có [@gingerich2001]. Những [[fossil>|hoá thạch]] không khớp hồi năm 1996 chưa phải là lời cuối cùng, vì những hoá thạch cần tìm khi ấy còn nằm trong đá.

Hãy để ý điều cây *không* nói. Nó không nói rằng cá voi sinh ra từ hà mã. Những con cá voi cổ nhất trong đá cổ hơn nhiều so với những con hà mã cổ nhất [@boisserie2005]. Tổ tiên ở vòng tròn không phải con này cũng không phải con kia. Từ đó cả hai dòng đều đã thay đổi, mỗi dòng một cách.

::: check chk:e1-13-name-the-parts
Một cây có các ngọn sồi, thông, rêu. Sồi và thông gặp nhau ở một nút, và dòng của rêu nhập vào ở thấp hơn. Phần nào của cây đại diện cho tổ tiên chung của cả ba? Hai loài nào là họ hàng gần nhất của nhau?
:::

::: check chk:e1-13-pig-and-camel
Trong @fig:e1-13-read-a-tree, lạc đà gần với lợn hơn hay với cá voi hơn? Hãy nêu lí do trong một câu có cụm từ *tổ tiên chung*.
:::

::: check chk:e1-13-same-height
Vì sao lợn đứng cao bằng cá voi trong hình, dù dòng của nó rời các dòng kia sớm hơn?
:::
