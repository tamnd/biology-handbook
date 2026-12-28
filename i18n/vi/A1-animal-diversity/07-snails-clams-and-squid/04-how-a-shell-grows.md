---
title: Vỏ lớn lên như thế nào
source: content/A1-animal-diversity/07-snails-clams-and-squid/04-how-a-shell-grows.md
source_hash: 9af89e5f
translator: agent:a1-ch07
reviewed_by: ""
---

Trẻ con mỗi năm lại chật giày. Con cua chật áo giáp thì vứt nó đi. Con ốc mang một cái vỏ suốt đời. Cái vỏ bé xíu lúc nó nở vẫn còn đó, ở trên đỉnh. Làm sao một ngôi nhà lớn lên được khi có người đang ở trong, mà lúc nào trông cũng như cũ?

## Vỏ mới ở mép

Hãy lướt ngón tay dọc một vỏ ốc sên vườn rỗng, từ đỉnh đến miệng. Bạn cảm thấy những đường mảnh chạy ngang cuộn vỏ. Mỗi đường từng là mép vỏ. Phần bên trái của @fig:a1-07-mantle-edge cho thấy vạt áo làm ra vỏ như thế nào.

1. Mép vạt áo nằm ở miệng vỏ và kết thúc bằng những nếp gấp. Một rãnh giữa các nếp tiết ra một lớp da mỏng bằng protein. Đó là lớp thứ nhất, và nó bảo vệ mặt ngoài.
2. Ở phía sau rãnh, vạt áo đưa chất vôi vào khe hẹp giữa nó và lớp da ấy. Chất vôi lớn lên thành tinh thể, với một ít protein ở giữa. Ở nhiều loại vỏ, các tinh thể đứng thẳng như bút chì trong hộp, thành những lăng trụ.
3. Vào sâu hơn, toàn bộ bề mặt vạt áo đặt xuống những tấm vôi mỏng và phẳng. Ở một số loại vỏ chúng óng ánh: đó là [xà cừ]{.idx}.
4. Vậy vỏ *dài* thêm chỉ ở mép, và *dày* thêm ở mặt trong. Các phần cũ ở nguyên chỗ và giữ nguyên hình dạng.

::: figure fig:a1-07-mantle-edge {fig=a1-07-mantle-edge width=1 alt="Bên trái, một lát cắt qua mép vỏ. Vỏ có ba lớp: một lớp da mỏng sẫm màu ở ngoài, một lớp dày gồm các lăng trụ đứng thẳng, và một lớp gồm những tấm mỏng phẳng ở trong. Vạt áo nằm bên dưới và kết thúc bằng một mép gấp nếp. Vỏ mới xuất hiện ở mép, và lớp trong dày lên trên khắp vạt áo. Bên phải, một vỏ cuộn phẳng lấy từ mô hình, với trục là một chấm. Một đường thẳng từ trục cắt đường viền ngoài của vỏ ở hai dấu, A ở vòng ngoài và B ở vòng trước đó."}
Bên trái, một lát cắt qua mép một cái vỏ có xà cừ, dưới dạng hình vẽ. Không phải vỏ nào cũng có ba lớp này. Bên phải, một cái vỏ phẳng của mô hình cuộn ở dưới, dành cho bài thực hành của mục này. Đó là hình của mô hình chứ không phải một cái vỏ đã được đo.
:::

Điều này trả lời dự đoán thứ hai của bạn: vỏ mới xuất hiện ở miệng vỏ.

Ngọc trai do chính những tế bào ấy làm ra khi ở sai chỗ. Nếu một mẩu da của vạt áo lọt vào mô bên dưới, các tế bào của nó lớn lên thành một cái túi kín. Cái túi làm việc nó vẫn làm và đặt xuống lớp này chồng lên lớp kia, bây giờ là vòng quanh [@cartwright2013].

## Một quy tắc và nhiều hình dạng

Một cái vỏ lớn lên ở một mép và giữ nguyên hình dạng thì theo một quy tắc đơn giản. Năm 1966, David Raup mô tả các vỏ cuộn bằng vài con số [@raup1966]. Chúng ta dùng ba số trong đó, theo cách các tác giả về sau giải thích [@okabe2017; @tendler2015].

::: model mod:a1-07-coiled-shell (Vỏ là một cái ống vừa quay vừa lớn) {lean="none: a chain of assumptions about shells"}
Vỏ là một cái ống có miệng tròn quay quanh một trục thẳng. Trong những bước quay nhỏ bằng nhau, mọi độ dài tăng lên cùng một số lần.

- $W$, *độ nở*, là số lần mà mọi độ dài tăng lên trong một vòng đầy đủ. Nó lớn hơn 1 và không đổi suốt đời.
- $D$ là khoảng cách từ trục đến mép trong của ống, chia cho khoảng cách từ trục đến mép ngoài. Với $D = 0$, ống chạm trục.
- $T$ là độ cao tính từ đỉnh xuống tâm của ống, chia cho khoảng cách từ tâm ấy đến trục. Với $T = 0$, vỏ phẳng.
:::

::: proposition prop:a1-07-turn-of-a-coil (Thêm một vòng của cuộn)
Hãy lấy mô hình vỏ cuộn với độ nở $W$ không đổi. Giả sử khoảng cách từ một điểm của miệng vỏ đến trục lúc đầu lớn hơn 0. Khi đó, ở mỗi góc, khoảng cách sau thêm một vòng đầy đủ bằng $W$ lần khoảng cách trước đó.
:::

::: proof
Gọi $r_0$ là khoảng cách lúc đầu, với $r_0 > 0$. Chia một vòng đầy đủ thành $n$ bước nhỏ bằng nhau. Trong mỗi bước, mọi độ dài tăng lên cùng một số lần, gọi là $q$. Sau $n$ bước chúng đã tăng $q^n$ lần, và đó là một vòng đầy đủ. Vậy $q^n = W$.

Bây giờ hãy dừng ở một góc bất kì, sau $k$ bước. Khoảng cách là $r_0 q^k$. Đi thêm một vòng đầy đủ, tức là thêm $n$ bước. Khoảng cách là
$$ r_0 q^{k+n} = r_0 q^k \times q^n = W \times r_0 q^k. $$
Đó là $W$ lần khoảng cách trước đó. Các bước có thể nhỏ tuỳ ý, nên có thể dừng ở mọi góc.
:::

Sau $m$ vòng, khoảng cách bằng $W^m$ lần khoảng cách đầu tiên. Vậy vỏ không lớn thêm cùng một *lượng* trong mỗi vòng. Nó tăng lên cùng một *số lần*. Chính điều này giữ hình dạng: tấm ảnh của cái vỏ non, khi phóng to, khớp lên cái vỏ già. @fig:a1-07-coil-shapes cho thấy ba con số ấy làm được gì.

::: figure fig:a1-07-coil-shapes {fig=a1-07-coil-shapes width=1 alt="Tám cái vỏ của mô hình trong hai hàng, mỗi cái có miệng cuối cùng màu đỏ và ba số W, D và T. Cuộn phẳng 2; 0,4; 0: các vòng chạm nhau. Cuộn phẳng hở 2; 0,7; 0: có khe giữa các vòng. Kiểu ốc anh vũ 3; 0,05; 0: miệng rộng và ít vòng. Kiểu bào ngư 20; 0,05; 0,5: gần như cả cái vỏ là vòng cuối. Kiểu ốc sên vườn 2; 0,1; 1,5: một hình nón thấp. Kiểu tháp 1,25; 0,05; 6: một hình nón cao có nhiều vòng. Lò xo lỏng 1,3; 0,6; 6: các vòng có khe hở. Kiểu trai 10 000; 0; 0,3: một cái bát rộng có đỉnh nhỏ."}
Tám hình dạng từ mô phỏng `coil`, mỗi hình có ba con số của nó. Miệng cuối cùng có màu đỏ. Tất cả đều là hình của mô hình, được chọn cho giống thứ có trong tên. Không cái nào là vỏ đã được đo.
:::

Cái vỏ kiểu trai ở cuối theo cùng quy tắc với con ốc. $W$ của nó là 10 000, nên nó đã lớn xong từ lâu trước khi vòng đầu tiên trọn vẹn, và không ai thấy cuộn nào. Vậy một cái bát và một cái tháp có thể đến từ một cách lớn lên.

::: simulation sim:a1-07-coil (Tám cái vỏ từ ba con số) {sim=coil}
Chương trình `coil` nhận $W$, $D$ và $T$ rồi tính đường đi của ống và các mép của nó. Nó ghi tám cái vỏ vào `sims/A1/coil/out/`. Với cái vỏ kiểu ốc sên vườn có $W = 2$, các khoảng cách sau 0 đến 4 vòng là 1, 2, 4, 8 và 16. Để lớn lên mười sáu lần, cái tháp với $W = 1.25$ cần 12,4 vòng, và cái vỏ kiểu trai cần 0,3 vòng.

*Điều nó bỏ qua.* Miệng của vỏ thật thường không tròn, và nó có thể nghiêng. Nhiều loại vỏ đổi $W$, $D$ hoặc $T$ khi lớn lên. Mô hình không có độ dày của thành, không có gờ và không có gai. Nó nói một hình dạng có thể được làm ra thế nào chứ không nói vì sao một con vật có hình dạng ấy.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./A1/coil -w 3`, và các khoảng cách là 1, 3, 9, 27 và 81. Giữ `-w 2 -t 0` và đổi `-d` từ 0,4 đến 0,6 (trong lệnh thì viết dấu chấm, `-d 0.4`): ở 0,5 các vòng hết chạm nhau. Quy tắc đứng sau điều này là $D = 1/W$ [@tendler2015].
:::

## Hãy đo nó

::: lab lab:a1-07-measure-w (Độ nở của một cái vỏ) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=5 people=none control="cái vỏ mô hình trong hình, có W đã biết và ghi trong phần lời giải, được đo theo cùng cách"}
*Câu hỏi.* Trong một vòng, một cái vỏ cuộn thật lớn lên bao nhiêu lần, và số lần ấy có giống nhau ở mỗi vòng không?

*Dự đoán của bạn.* $W$ của một vỏ ốc gần với 1,2, với 2 hay với 5?

::: safety
Hãy dùng một cái vỏ rỗng mà bạn đã có sẵn, hoặc một tấm ảnh. Đừng bắt ốc sống, và đừng lấy vỏ ở bãi biển được bảo vệ. Rửa vỏ cũ và rửa tay bằng xà phòng. Mép vỡ có thể cứa đứt tay.
:::

*Bạn cần.* Một cái thước có milimét, một cái bút chì nhọn và giấy, phần bên phải của @fig:a1-07-mantle-edge, và một vỏ cuộn rỗng hoặc ảnh của nó, chụp thẳng từ phía trên đỉnh. Cuộn phẳng của ốc sừng cừu là trường hợp dễ nhất.

*Các bước.*

1. *Đối chứng.* Hãy bắt đầu với hình trong sách. Đo từ chấm ở trục đến dấu A và đến dấu B. Chia số thứ nhất cho số thứ hai. Đó là $W$.
2. Vẽ thêm bốn đường thẳng từ chấm ấy ở những góc khác. Đo và chia lại. Bạn có năm giá trị.
3. Lấy tấm ảnh. Đánh dấu trục ở đỉnh. Vẽ một đường từ đó cắt qua vòng cuối, và đo đến mép ngoài của vòng cuối và của vòng trước đó. Làm như thế ở năm góc.
4. Làm lại một lần nữa, lùi vào trong một vòng.

*Từ độ dài đến câu trả lời.* Hãy lấy giá trị trung bình và độ phân tán của năm giá trị, cho vòng ngoài và cho vòng trong. Trong mô hình, hai vòng cho kết quả như nhau.

*Nên chờ sai số bao nhiêu.* Bạn đọc mỗi độ dài chính xác đến khoảng nửa milimét. Giả sử A ở 45 mm và B ở 15 mm. Khi đó $W$ là 3. Nhưng nó có thể là bất kì số nào từ $44.5/15.5 = 2.87$ đến $45.5/14.5 = 3.14$. Vậy hãy ghi một chữ số sau dấu phẩy và không hơn. Độ dài ngắn hơn gây ra phần lớn sai số, nên hãy dùng hình to.

*Điều gì có thể sai.* Chấm không nằm trên trục: khi đó các giá trị lên xuống khi bạn đi vòng quanh. Tấm ảnh chụp nghiêng. Vỏ cao, và các vòng che nhau. Hoặc con ốc đã đổi $W$ theo tuổi, và khi đó mô hình không khớp với cái vỏ này.
:::

::: check chk:a1-07-painted-sign
Bạn chấm một chấm trắng lên mép vỏ của một con ốc sên vườn non. Một năm sau vỏ rộng gấp đôi. Chấm ấy ở đâu, và nó to bao nhiêu?
:::

::: check chk:a1-07-lose-contact
Một cái vỏ phẳng của mô hình có $W = 4$ và $D = 0.3$. Các vòng của nó có chạm nhau không?
:::
