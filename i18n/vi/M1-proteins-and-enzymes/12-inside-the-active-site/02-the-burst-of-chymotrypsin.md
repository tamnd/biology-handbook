---
title: Đợt vọt của chymotrypsin
source: content/M1-proteins-and-enzymes/12-inside-the-active-site/02-the-burst-of-chymotrypsin.md
source_hash: "bdd8d8ca"
translator: agent:m1-ch12
reviewed_by: ""
---

Rót một chất lỏng không màu vào một chất lỏng không màu, và hỗn hợp hoá vàng. Chất lỏng thứ nhất chứa chymotrypsin. Chất lỏng thứ hai chứa *p*-nitrophenyl acetate, một ester nhỏ: một nhóm acetyl gắn trên oxygen của nitrophenol. Khi ester bị cắt, nitrophenol được giải phóng, và trong một dung dịch hơi có tính base nó có màu vàng. Vậy màu đếm số liên kết đã bị cắt.

Brian Hartley và B. A. Kilby công bố công trình với những ester như thế vào năm 1954 [@hartley1954]. Ester dễ cắt hơn liên kết peptide, còn phản ứng thì đủ chậm và đủ màu để theo dõi được từ những khoảnh khắc đầu tiên.

## Nhanh, rồi chậm

Bạn nghĩ màu vàng sẽ tăng đều chừng nào cơ chất còn nhiều. Nó không bắt đầu như thế. Màu nhảy vọt lên ngay lập tức, rồi sau đó mới đi lên chậm theo một đường thẳng, như trong @fig:m1-12-burst. Cú nhảy ấy gọi là đợt vọt. Một nghiên cứu về sau ở pH 8,0 và 25 °C thấy cùng một hình dạng, cả ở màu lẫn ở nhiệt của phản ứng [@nakamura1979].

Trong trường hợp lí tưởng, cú nhảy bằng một phân tử nitrophenol cho mỗi phân tử enzyme.

Điều đó có nghĩa là gì? Nếu enzyme cắt ester trong một bước và được tự do ngay, thì vòng đầu tiên sẽ giống vòng thứ một trăm, và sẽ không có cú nhảy nào. Vậy một vòng phải có hai phần: một phần nhanh giải phóng màu vàng, và một phần chậm phải xong thì vòng sau mới bắt đầu được. Ở khoảnh khắc đầu tiên, tất cả phân tử enzyme cùng làm phần nhanh. Sau đó mỗi phân tử kẹt lại ở phần chậm, và màu vàng phải đợi nó.

::: figure fig:m1-12-burst {fig=m1-12-burst width=1 alt="Phần a: đồ thị nitrophenol theo thời gian từ 0 đến 20 giây. Đường cong dốc lên tới khoảng 20 micromol mỗi lít, rồi đi lên theo đường thẳng tới 32. Một đường đứt nét kéo phần thẳng ngược về 20 ở thời điểm không, và một dấu ngoặc ghi độ cao này là đợt vọt. Phần b: trong bước nhanh, nhóm acetyl chuyển sang enzyme và nitrophenol màu vàng rời đi. Trong bước chậm, nước đến và acetate rời đi, rồi enzyme lại tự do."}
(a) Hình dạng của một đợt vọt, một ví dụ với các con số tự đặt: 20 micromol enzyme mỗi lít và rất nhiều ester. (b) Cách đọc đường cong ấy thành hai bước. Enzyme màu mận, nhóm acetyl màu xanh lam. Hình không theo tỉ lệ.
:::

## Đọc đường cong

Sản phẩm ở một thời điểm bất kì bằng đợt vọt cộng với tốc độ chậm nhân thời gian. Viết cho phần thẳng của đường cong thì được

$$[\mathrm{P}] = B + v\,t$$

trong đó $[\mathrm{P}]$ là lượng nitrophenol trong một lít, $B$ là độ cao của đợt vọt và $v$ là độ dốc của phần thẳng.

::: example ex:m1-12-burst-sum (Hai con số từ một đường cong)
Lấy đường cong tự đặt của @fig:m1-12-burst. Phần thẳng đi từ 26 micromol mỗi lít ở giây thứ 10 đến 32 ở giây thứ 20. Độ dốc, tính bằng micromol mỗi lít trong một giây, là

$$\frac{32 - 26}{20 - 10} = 0.6$$

Kéo đường thẳng ngược về thời điểm không, và độ cao của đợt vọt là $26 - 0.6 \times 10 = 20$ micromol mỗi lít. Có 20 micromol enzyme mỗi lít, nên trong đợt vọt mỗi phân tử enzyme làm ra một phân tử màu vàng. Ở phần thẳng, mỗi enzyme làm ra $0.6/20 = 0.03$ phân tử trong một giây, nên một vòng trọn vẹn mất khoảng $1/0.03 \approx 33$ giây.
:::

Đợt vọt còn một công dụng thứ hai: nó đếm số trung tâm hoạt động còn làm việc, kể cả khi một phần enzyme đã hỏng.

## Cái gì dính vào enzyme?

Sau bước nhanh, nitrophenol màu vàng đã đi rồi, nhưng nhóm acetyl chưa ra ngoài dưới dạng acetate. Hẳn là nó vẫn còn trên enzyme. Có thể thử phỏng đoán này, vì một nhóm acetyl có thể được đánh dấu bằng carbon phóng xạ. Trong môi trường acid, bước chậm còn chậm hơn nhiều, nên có thể lấy enzyme cùng dấu của nó ra và giữ lại. Một bài báo năm 1955 mang chính tên của hợp chất này: acetyl-chymotrypsin [@balls1955].

::: definition def:m1-12-acyl-enzyme (Acyl-enzyme) {lean="none: a name of a kind of molecule"}
Một **acyl-enzyme** là một enzyme có một [[acyl-group|nhóm acyl]] của cơ chất nối vào một trong các mạch bên của nó bằng một liên kết cộng hoá trị. Nó là một chất trung gian: một bước của phản ứng tạo ra nó, và một bước sau cắt nó.
:::

Nhưng một hợp chất có thể cất vào lọ cũng có thể chỉ là một sản phẩm phụ. Nếu nó nằm trên con đường từ cơ chất tới sản phẩm, nó phải vỡ ra đủ nhanh.

::: evidence ev:m1-12-acetyl-path (Acetyl-chymotrypsin có nằm trên con đường ấy không?)
*Câu hỏi.* Có phải enzyme được tự do trở lại nhờ mất nhóm acetyl cho nước trong một bước, và nhanh đúng như toàn bộ phản ứng đòi hỏi?

*Phương pháp.* Acetyl-chymotrypsin mang carbon phóng xạ được đưa tới pH 6. Các tác giả theo dõi bốn thứ theo thời gian: dấu phóng xạ trên enzyme, acetate tự do, hoạt tính quay trở lại, và tốc độ mà enzyme tách *p*-nitrophenyl acetate [@riddles1978].

*Đối chứng.* Bốn thứ này được đo bằng những cách khác nhau. Nếu có thêm một chặng ẩn, thì acetate hoặc hoạt tính sẽ trở lại muộn hơn lúc dấu phóng xạ rời đi.

*Kết quả.* Cả bốn cho cùng một tốc độ trong phạm vi sai số của phép đo.

*Loại trừ.* Một nhóm acetyl nằm trên enzyme như một sản phẩm phụ chậm chạp, và một chặng sống lâu nữa nằm giữa acetyl-enzyme và enzyme tự do.

*Còn bỏ ngỏ.* Các tốc độ không nói nguyên tử nào của enzyme mang nhóm ấy. Với một peptide, bước quyết định tốc độ có thể là một bước khác.
:::

Năm 1991 người ta còn cân được cả acyl-enzyme. Trong máy khối phổ, chymotrypsin lúc đang phản ứng nặng hơn lúc trước và sau phản ứng, đúng bằng khối lượng của nhóm acyl [@ashton1991].

Vậy enzyme không ép nước vào liên kết. Nó nhận nhóm acyl *lên chính mình*, rồi sau đó mới đưa nhóm ấy cho nước. Đây là xúc tác cộng hoá trị, và toàn bộ phản ứng là hai lần chuyển nhóm acyl nối tiếp nhau. Nguyên tử nhận nhóm ấy là oxygen của một serine, serine số 195 trong chuỗi. Chymotrypsin có 26 serine khác, và chúng không làm gì như thế. Serine số 195 có cái gì mà chúng không có?

::: check chk:m1-12-half-enzyme
Bạn lặp lại thí nghiệm của @fig:m1-12-burst với một nửa lượng enzyme và cùng ester ấy. Độ cao của đợt vọt thay đổi ra sao, và độ dốc của phần thẳng thay đổi ra sao?
:::

::: check chk:m1-12-no-burst
Với một cơ chất khác, chymotrypsin không cho đợt vọt nào, dù acyl-enzyme vẫn được tạo ra như trước. Vậy lần này bước nào phải là bước chậm?
:::
