---
title: Đếm những bản sao chung
source: content/E1-evolution/11-cooperation-and-conflict/02-counting-shared-copies.md
source_hash: 051916df
translator: agent:e1-ch11
reviewed_by: ""
---

Krakauer so sánh DNA của các con gà tây trong một đội tại mười vị trí mà chim thường khác nhau. Các con trống của một đội có chung nhiều hơn hẳn so với hai con trống lấy ngẫu nhiên từ cùng đàn. Chúng trông như anh em [@krakauer2005]. Vì sao điều đó lại quan trọng? Vì một người anh em mang những bản sao của cùng các allele. Một allele có thể trở nên phổ biến hơn theo hai đường: qua con của thể mang nó, và qua con của những kẻ khác có mang một bản sao của nó. Mục này đếm đường thứ hai.

## Theo dõi một bản sao bằng đồng xu

Hãy lấy một con chim, và trong nó một bản sao của một allele hiếm. Hiếm nghĩa là bạn không cần trông đợi gặp nó ở một kẻ xa lạ. Con chim nhận nó từ mẹ hoặc từ bố. Khả năng anh em ruột của nó cũng có một bản sao là bao nhiêu?

Giả sử bản sao đến từ mẹ. Con mẹ có hai bản sao của gene, bản hiếm và một bản khác. Khi tạo một trứng, nó truyền đi một trong hai, và hai khả năng bằng nhau. Đó là một lần tung đồng xu. Với con chim thứ nhất, đồng xu đã rơi vào bản hiếm. Với người anh em, đồng xu được tung lại, và nó rơi vào bản hiếm với khả năng $1/2$. Nếu bản sao đến từ bố, vẫn đúng những lời ấy với "tinh trùng" thay cho "trứng". Vậy khả năng là một nửa trong cả hai trường hợp.

Anh em *chỉ chung một bên* có chung một bố hoặc một mẹ, ở đây giả sử là mẹ. Bây giờ bạn cần hai điều. Bản sao phải đến từ mẹ chứ không từ bố: khả năng $1/2$. Và mẹ phải truyền nó đi lần nữa: khả năng $1/2$. Cả hai cùng xảy ra với khả năng $1/2 \times 1/2 = 1/4$.

::: definition def:e1-11-relatedness (Hệ số họ hàng) {lean="none: an expected share over a pedigree, used here with whole numbers of steps; the counting rule is stated in words"}
Hãy lấy một bản sao của một gene ở một cá thể. **Hệ số họ hàng** $r$ của cá thể này với một cá thể khác là khả năng cá thể kia có một bản sao đến từ cùng một tổ tiên, cách đây vài thế hệ.
:::

Có hai điều cần cẩn thận. Thứ nhất, $r$ nói về các bản sao *từ cùng một tổ tiên gần*. Mọi con gà tây đều có chung hầu hết các chữ cái DNA, và người có chung hầu hết các chữ cái với tinh tinh. Những thứ đó không được đếm. Cái được đếm là hai cá thể giống nhau hơn bao nhiêu so với hai thành viên ngẫu nhiên của quần thể. Với một thành viên ngẫu nhiên, $r = 0$. Thứ hai, $r$ là trung bình trên nhiều gene. Ở riêng một gene, hai anh em hoặc có chung bản sao, hoặc không.

## Đọc nó từ một phả hệ

Bạn có thể tìm $r$ từ một phả hệ bằng ngón tay. Bắt đầu ở một cá thể, đi lên đến một tổ tiên mà cả hai có chung, rồi đi xuống cá thể kia. Mỗi bước truyền một bản sao đi, hoặc không, với khả năng $1/2$. Vậy hãy nhân một phần hai cho mỗi bước. Khi có hai tổ tiên chung thì có hai đường, và bạn cộng chúng lại.

- *Mẹ và con.* Một bước: $1/2$.
- *Anh chị em ruột.* Lên mẹ rồi xuống, hai bước, $1/4$. Cũng như thế qua bố, $1/4$. Cộng lại $1/2$.
- *Anh chị em chỉ chung bố hoặc mẹ.* Một đường có hai bước: $1/4$.
- *Dì và cháu gái.* Từ dì lên một ông bà, xuống bố hoặc mẹ, xuống cháu: ba bước, $1/8$. Có hai ông bà, nên là $1/4$.
- *Anh chị em họ gần nhất.* Bốn bước qua mỗi người trong hai ông bà chung: $1/16 + 1/16 = 1/8$.

@fig:e1-11-family-tree đặt các con số này vào chỗ của chúng. Mỗi thế hệ nằm giữa hai họ hàng làm con số giảm một nửa.

::: figure fig:e1-11-family-tree {fig=e1-11-family-tree width=1 alt="Một phả hệ có ba hàng. Hàng trên: hai ông bà. Hàng giữa: người bố đến từ ngoài gia đình, mẹ, em gái của mẹ và chồng của dì. Hàng dưới: một chị em cùng bố ở bên trái, rồi bản thân là một vòng tròn tô màu nhấn, chị em ruột, và một em họ. Các con số dưới tên cho biết hệ số họ hàng với bản thân: mẹ một phần hai, bố một phần hai, dì một phần tư, ông bà một phần tư, chị em ruột một phần hai, chị em cùng bố một phần tư, em họ một phần tám, chồng của dì 0."}
Hệ số họ hàng với cá thể mang chữ "bản thân". Các đường nối bố mẹ với con. Mỗi bước dọc theo một đường làm giảm một nửa khả năng có chung một bản sao.
:::

::: example ex:e1-11-litter (Chị em khác bố)
Một con sóc đất cái giao phối trung bình với 2,1 con đực [@sherman1977]. Hãy lấy một lứa có hai bố, mỗi bố có một nửa số con. Với một con gái trong lứa, một con khác của lứa có cùng bố với khả năng khoảng một nửa, và khi đó $r = 1/2$. Nếu không thì $r = 1/4$. Trung bình trên cả lứa là
$$ \frac{1}{2} \times \frac{1}{2} + \frac{1}{2} \times \frac{1}{4} = 0.375. $$
Vậy một lứa có hai bố nằm chính giữa anh chị em ruột và anh chị em chỉ chung mẹ.
:::

## Đồng xu có khớp với DNA không?

Đồng xu là một mô hình. Nó dựa vào sự chia công bằng các nhiễm sắc thể trong [[meiosis|giảm phân]]. Phả hệ trong tự nhiên thường sai, vì con đực được thấy bên một con cái chưa chắc là bố. Vì vậy phép đếm cần một phép thử.

::: evidence ev:e1-11-known-kin (Họ hàng đã biết có chung một nửa không?)
*Câu hỏi.* Anh chị em ruột, và mẹ với con, có chung nhiều như đồng xu tiên đoán, tức một nửa, hay không?

*Phương pháp.* Krakauer đọc mười vị trí hay biến đổi trong DNA của gà tây. Một phương pháp tính bằng máy đổi các chỗ trùng ở những vị trí này thành một ước lượng của $r$, được chỉnh sao cho hai con chim ngẫu nhiên của quần thể cho 0 [@krakauer2005].

*Đối chứng.* Những con chim trong phép thử này có gia đình đã biết bằng cách khác: 12 cặp gồm một mẹ và con, và 10 cặp anh chị em ruột đã biết.

*Kết quả.* Mẹ và con cho $r = 0.46$, với sai số chuẩn 0,03. Anh chị em ruột cho $r = 0.52$, với sai số chuẩn 0,05. Cả hai đều phù hợp với một nửa. Các con trống trong những đội khoe mẽ cho 0,42, với sai số chuẩn 0,07.

*Loại trừ.* Nó loại trừ ý rằng các đội là những con trống chỉ tình cờ kiếm ăn gần nhau. Các cặp ngẫu nhiên trong đàn sẽ cho một giá trị gần 0.

*Còn bỏ ngỏ.* Với mười vị trí trong DNA, không thể phân biệt từng cặp riêng lẻ: một cặp anh em chỉ chung một bên có thể tình cờ trông như anh em ruột. Trung bình trên nhiều cặp đáng tin hơn bất kì cặp nào.
:::

Giá trị 0,42 nằm giữa anh em chỉ chung một bên và anh em ruột, và gần anh em ruột. Hầu hết các đội là anh em ruột, và một số có lẽ là anh em chỉ chung một bên. Bây giờ bạn có đủ ba con số mà câu đố cần: được 6,1 con, mất 0,9 con, và phần chung là 0,42.

::: lab lab:e1-11-coin-sisters (Hai chị em từ một đồng xu) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=20 people=none control="cùng phép đếm cho hai chị em chỉ chung mẹ, nên đồng xu của bố không thể trùng"}
*Câu hỏi.* Hai chị em có chung bao nhiêu, và phần chung ấy thay đổi bao nhiêu từ gene này sang gene khác?

*Tiên đoán của bạn.* Hãy viết ra phần bản sao trùng nhau mà bạn chờ đợi cho hai chị em ruột, và cho hai chị em chỉ chung mẹ.

::: safety
Bài thực hành này dùng một đồng xu, giấy và một cây bút chì. Nó không có nguy hiểm nào ngoài một đồng xu trên sàn, nên hãy nhặt nó lên trước khi có người giẫm phải. Hãy để đồng xu xa trẻ nhỏ, vì các em có thể cho vào miệng.
:::

*Các bước.*

1. Kẻ một bảng có 20 hàng, mỗi hàng cho một gene, và bốn cột: mẹ sang chị, mẹ sang em, bố sang chị, bố sang em.
2. Tung đồng xu cho mỗi ô. Ngửa nghĩa là bố hoặc mẹ đã truyền bản sao thứ nhất của mình, và sấp là bản sao thứ hai.
3. Với mỗi gene, đếm số chỗ trùng: hai ô của mẹ giống nhau, và hai ô của bố giống nhau. Một gene có thể có 0, 1 hoặc 2 chỗ trùng.
4. Cộng mọi chỗ trùng và chia cho 40. Đây là phần bản sao mà hai chị em có chung.
5. Bây giờ làm với hai chị em chỉ chung mẹ. Chỉ dùng hai cột của mẹ, và lại chia số chỗ trùng cho 40.

*Điều nên chờ đợi.* Chị em ruột ra gần 0,5 và chị em chỉ chung mẹ ra gần 0,25. Trong nhiều cặp với 20 gene, khoảng hai phần ba nằm giữa 0,42 và 0,58.

*Điều gì có thể sai.* Bạn coi 20 gene như những đồng xu riêng rẽ. Các gene nằm cạnh nhau trên một nhiễm sắc thể được truyền cùng nhau, nên chị em thật biến thiên nhiều hơn những đồng xu riêng rẽ cho thấy.

*Tiếp theo.* Hãy chơi lại với 5 gene và với 40 gene. Trường hợp nào tản rộng hơn, và điều đó nói gì về mười vị trí DNA của Krakauer?
:::

::: check chk:e1-11-grandmother
Hệ số họ hàng của một bà với cháu mình là bao nhiêu? Giữa hai anh em họ có mẹ là chị em chỉ chung một bên thì là bao nhiêu?
:::

::: check chk:e1-11-share-letters
Một tờ báo viết: "Chúng ta có chung một nửa DNA với anh em mình và 98 phần trăm với tinh tinh, vậy tinh tinh là họ hàng gần hơn." Sai ở đâu?
:::
