---
title: Lỗ hổng mà Mendel đã lấp
source: content/E1-evolution/02-the-idea-of-darwin-and-wallace/07-the-gap-that-mendel-closed.md
source_hash: 4256b800
translator: agent:e1-ch02
reviewed_by: ""
---

Darwin lai bồ câu đuôi quạt trắng với bồ câu barb đen. Các con không trắng cũng không đen, mà lốm đốm nâu và đen. Ông lai những con chim này với nhau, và một con chim cháu có màu xanh lam, với phần lưng dưới trắng và hai vạch đen trên cánh như bồ câu núi hoang dã [@darwin1859]. Không con chim ông bà nào có màu xanh lam. Ở quãng giữa, màu xanh lam đã ở đâu?

Darwin thấy con chim xanh lam, và ông không trả lời được. Ông biết *rằng* con giống bố mẹ, và để bắt đầu, lập luận của ông không cần gì hơn thế. Chương đầu của *Nguồn gốc các loài* nói công khai rằng các quy luật di truyền là chưa biết [@darwin1859]. Nhưng phần lớn người thời ông có một câu trả lời ngầm: con là hỗn hợp của bố mẹ, như sơn hồng là hỗn hợp của đỏ và trắng. Tập G1 gọi điều này là [[blending-inheritance]]. Và nếu nó đúng, chọn lọc tự nhiên sẽ sớm không còn gì để tác động.

## Pha trộn ăn mòn các khác biệt ra sao

Hãy lấy một tính trạng đo được, chẳng hạn chiều dài của một chiếc lá. Giả sử mỗi cây con đúng bằng trung bình của hai cây bố mẹ, và các cây bố mẹ gặp nhau ngẫu nhiên. Một cây bố mẹ lá dài thường sẽ gặp một cây lá không dài bằng, và một cây lá ngắn thường gặp một cây lá không ngắn bằng. Vì vậy các con nằm gần khoảng giữa hơn bố mẹ của chúng. Sau mỗi thế hệ, cả quần thể đứng sát nhau hơn.

Nhanh đến đâu? Tập F4 đo độ trải của một quần thể bằng phương sai, tức trung bình của bình phương khoảng cách đến số trung bình. Nói bằng lời: dưới pha trộn, phương sai của đời con bằng một nửa phương sai của đời bố mẹ.

::: proposition prop:e1-02-blending-halves (Pha trộn giảm phương sai một nửa) {lean="none: the proof is one line of arithmetic with the variance of a sum, shown in full in the text"}
Giả sử mỗi thành viên của một thế hệ là trung bình của hai bố mẹ được rút ngẫu nhiên và độc lập với nhau từ thế hệ trước. Nếu thế hệ đó có phương sai $V_0$, thì sau $n$ thế hệ phương sai là
$$ V_n = \frac{V_0}{2^n}. $$
:::

::: proof
Viết $X$ và $Y$ cho giá trị của hai bố mẹ. Cả hai có phương sai $V_0$, và chúng độc lập, nên phương sai của $X+Y$ là $2V_0$. Con có giá trị $\frac{X+Y}{2}$. Kích thước giảm một nửa thì phương sai còn một phần tư, nên $V_1 = \frac{2V_0}{4} = \frac{V_0}{2}$. Lặp lại cùng bước đó cho $\frac{V_0}{4}$, và cứ thế tiếp tục.
:::

::: example ex:e1-02-ten-generations (Mười thế hệ pha trộn)
Cho lá của một quần thể có phương sai \qty{16}{mm^2}, tức độ lệch chuẩn là \qty{4}{mm}. Sau một thế hệ phương sai là \qty{8}{mm^2}. Sau mười thế hệ nó là $16/2^{10} = 16/1024$, tức khoảng \qty{0.016}{mm^2}, và độ lệch chuẩn khoảng \qty{0.13}{mm}. Các cây đã giống nhau như những bản in. Đây là các con số đặt ra, nhưng hệ số 1024 đúng với mọi điểm xuất phát.
:::

R. A. Fisher tính điều này năm 1930 ở phần mở đầu cuốn sách của ông về chọn lọc tự nhiên. Nếu mỗi thế hệ các khác biệt giảm một nửa mà quần thể vẫn có cùng độ trải hết năm này đến năm khác, thì một nửa mọi khác biệt phải là mới trong mỗi thế hệ. Chưa đến một phần nghìn sẽ có tuổi mười thế hệ [@fisher1930]. Chưa ai từng thấy các khác biệt di truyền đổ vào với tốc độ như vậy. Vậy một học thuyết pha trộn mâu thuẫn với mọi đồng cỏ vẫn đa dạng như trước.

## Đòn tấn công của người kĩ sư

Năm 1867, kĩ sư Fleeming Jenkin biến điều này thành một đòn tấn công vào *Nguồn gốc các loài*. Hãy nghĩ đến một dạng mới đơn lẻ trong một quần thể lớn. Nó phải ghép đôi với dạng phổ biến, và con của nó có một nửa lợi thế của nó, cháu của nó có một phần tư. "Dạng lạ ấy sẽ bị số đông nhấn chìm", ông viết, "và sau vài thế hệ nét riêng của nó sẽ bị xoá sạch" [@jenkin1867]. Dạng lạ ở đây, tiếng Anh thời đó gọi là "sport", là một cây hay một con vật đơn lẻ khác hẳn những cá thể còn lại. Tập G1 gắn con số cho điều này trong @est:swamping.

Darwin coi đó là chuyện nghiêm túc. Tháng 2 năm 1869, ông viết cho Wallace rằng Jenkin đã thuyết phục ông là các biến dị đơn lẻ được gìn giữ hiếm hơn nhiều so với ông từng nghĩ [@darwin1869letter]. Ông dựa nhiều hơn vào những khác biệt nhỏ mà nhiều thành viên cùng có một lúc. Điều đó giúp chống lại sự nhấn chìm, nhưng không chặn được sự giảm một nửa. Ông cũng giữ các tác động di truyền của việc dùng và không dùng trong học thuyết của mình, bên cạnh chọn lọc. Năm 1868, ông đã in một phỏng đoán về những hạt nhỏ tụ về từ khắp cơ thể vào trứng và phấn hoa, và nó nhằm giải thích cả hai [@darwin1868; @burkhardt2013]. Không phép thử nào ủng hộ nó.

Vậy là hai tiền đề đầu của lập luận kéo ngược nhau. Chọn lọc cần biến dị, còn di truyền như người ta hình dung thì phá huỷ biến dị. Một lỗ hổng trung thực trong một học thuyết tốt trông như thế này: các sự kiện từ người gây giống và từ tự nhiên nói rằng các khác biệt tồn tại lâu dài, và không ai nói được bằng cách nào.

## Những hạt đậu đã nói gì

Một năm trước bài phê bình của Jenkin, năm 1866, Gregor Mendel đã in câu trả lời ở Brno [@mendel1866]. Tập G1 kể câu chuyện về những cây đậu của ông. Bố mẹ trao lại các đơn vị, ngày nay gọi là allele. Các đơn vị gặp nhau trong cây con, rồi lại chia tay, không thay đổi, khi cây ấy tạo phấn hoa và trứng của chính nó. Một hoa trắng vắng mặt ở một thế hệ quay lại ở thế hệ sau, trắng như trước.

Bây giờ hãy cho cùng quần thể ấy chạy với các đơn vị thay cho sơn, như trong @fig:e1-02-blend-vs-units. Lấy một tính trạng có hai allele, và cho mỗi bản sao của allele đỏ cộng 1 vào màu. Bố mẹ có các giá trị 0, 1 và 2 với tỉ lệ $\frac14$, $\frac12$ và $\frac14$. Một nửa số phấn hoa và trứng mang allele đỏ. Vậy đời con lại có các giá trị 0, 1 và 2 với tỉ lệ $\frac14$, $\frac12$ và $\frac14$. Độ trải vẫn như cũ, và nó cứ giữ như cũ.

::: figure fig:e1-02-blend-vs-units {fig=e1-02-blend-vs-units width=1 alt="Hai hàng, mỗi hàng ba biểu đồ cột. Mọi biểu đồ có giá trị màu từ 0 đến 2 trên trục ngang và tỉ lệ trong quần thể trên trục đứng. Cả hai hàng bắt đầu với các cột ở 0, 1 và 2 với tỉ lệ một phần tư, một nửa và một phần tư. Ở hàng trên, pha trộn, các cột dồn về giữa sau một thế hệ và dồn thêm nữa sau hai thế hệ, còn các cột ngoài co lại gần như không còn. Ở hàng dưới, đơn vị, ba cột giống nhau ở cả ba thế hệ."}
Hai bức tranh về di truyền, chạy từ cùng một điểm đầu với bố mẹ ghép đôi ngẫu nhiên. Trên: dưới pha trộn, con là trung bình của bố mẹ, và phương sai giảm một nửa mỗi lần. Dưới: với các đơn vị của Mendel, ba lớp quay lại với cùng tỉ lệ. Các biểu đồ được tính ra, không phải đo được.
:::

Đây lại là con bồ câu xanh lam. Màu hoang dã của nó không được tạo mới. Các đơn vị cho màu ấy đã có trong ông bà trắng và ông bà đen, bị các đơn vị khác che đi, và phép lai thứ hai đưa chúng lại với nhau [@darwin1859]. Cái Darwin thiếu là một quy luật cho phép một tính trạng ẩn đi rồi trở lại nguyên vẹn.

::: remark rem:e1-02-fisher-link (Các đơn vị giữ được gì)
Ba điều theo sau từ những đơn vị không pha trộn. Các khác biệt tồn tại lâu dài, nên thế hệ nào chọn lọc cũng có cái để tác động. Một dạng hiếm không bị pha loãng, nên một allele tốt giữ trọn tác động của nó trong mỗi cơ thể mang nó. Và nguồn cung các khác biệt mới có thể nhỏ. Những thay đổi cung cấp chúng là [[mutation>]], và Chương 4 nói về chúng.
:::

Ngô ở Illinois thử hai bức tranh này. Nếu pha trộn đúng, sau mười thế hệ chỉ còn chưa đến một phần nghìn phương sai của năm 1896, và việc chọn bố mẹ sẽ sớm chẳng làm được gì. Lượng dầu vẫn tiếp tục tăng suốt một trăm thế hệ, và kho khác biệt di truyền vẫn chưa cạn (@ev:e1-02-maize-oil).

## Hai nửa của một học thuyết

Có phải Darwin có bài báo của Mendel trên giá sách mà không đọc? Câu chuyện này hay được kể, và nó sai. Không có dấu hiệu nào cho thấy ông biết các kết quả của Mendel [@berry2022]. Ngược lại, Mendel đã đọc *Nguồn gốc các loài* bằng tiếng Đức [@berry2022].

Hai nửa chỉ gặp nhau sau năm 1900, khi bài báo của Mendel được tìm lại. Ngay cả khi đó nhiều người coi chúng là đối thủ. Đậu của Mendel vàng hoặc xanh lục, còn các khác biệt của Darwin thì nhỏ và liền mạch. Năm 1918, Fisher cho thấy rằng nhiều đơn vị, mỗi đơn vị có tác động nhỏ, cho ra những đường cong trơn mà những người đo cơ thể đã tìm thấy [@fisher1918]. Từ đó một học thuyết chứa cả hai. Tập E2 làm phần toán của nó.

Lỗ hổng này dạy gì về khoa học? Lập luận của Darwin vững dù có một lỗ hổng, vì lập luận chỉ cần sự thật là có di truyền chứ không cần nguyên nhân của nó. Lỗ hổng vẫn là một mối nguy thật, và những người phê bình ông đã đúng khi nhấn vào đó. Một học thuyết có thể đúng ở đường nét chính trước khi mọi phần của nó được biết. Nhưng người ta phải nói phần nào còn thiếu, và Darwin đã nói.

::: check chk:e1-02-paint-or-beads
Trộn sơn đỏ với sơn trắng. Rồi trộn hạt cườm đỏ với hạt cườm trắng. Từ hỗn hợp nào bạn lấy lại được màu đỏ thuần, và mỗi hỗn hợp đại diện cho cái gì trong phần này?
:::

::: check chk:e1-02-halving
Một tính trạng có phương sai 64 theo một đơn vị nào đó. Sau ba thế hệ pha trộn nó là bao nhiêu? Sau ba thế hệ với các đơn vị của Mendel và không có chọn lọc thì sao?
:::
