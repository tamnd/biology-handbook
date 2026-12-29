---
title: Cái mà enzyme không thể thay đổi là cân bằng
source: content/M1-proteins-and-enzymes/10-how-enzymes-speed-up-reactions/03-enzyme-keeps-the-equilibrium.md
source_hash: "0f560ce1"
translator: agent:m1-ch10
reviewed_by: ""
---

Tế bào của bạn biến fumarate thành malate. Fumarate có bốn nguyên tử carbon và một liên kết đôi ở giữa. Nước cộng vào liên kết đôi, và thế là có malate. Không có enzyme, một nửa số fumarate cần 700 000 năm. Có enzyme fumarase, đó là chuyện vài phút tới vài giờ trong ống nghiệm.

Phản ứng chạy theo cả hai chiều: malate có thể mất nước trở lại. Vậy hỗn hợp dừng ở một [[chemical-equilibrium|cân bằng]] có cả hai chất trong đó. Tỉ số lúc đã yên là [[equilibrium-constant|hằng số cân bằng]]:

$$ K = \frac{[\text{malate}]}{[\text{fumarate}]}. $$

(Nước có dư nhiều tới mức lượng của nó không đổi, nên người ta bỏ nó ra ngoài.) Bây giờ bạn thêm một chút protein, và phản ứng chạy nhanh hơn nhiều triệu lần. Hỗn hợp có dừng lại ở một chỗ khác không?

## Enzyme khoẻ, enzyme mệt

Năm 1953 Hans Krebs công bố một bảng số cẩn thận về phản ứng này. Một trong ba lần thử của ông chạy chậm, và chính lần ấy trả lời câu hỏi của ta.

::: evidence ev:m1-10-same-rest (Tình trạng của enzyme có đổi điểm dừng không?)
*Câu hỏi.* Khi fumarase làm việc, tỉ số cuối cùng giữa malate và fumarate có phụ thuộc vào việc enzyme mạnh hay yếu không?

*Phương pháp.* Hans Krebs bắt đầu với fumarate, ở \qty{25}{°C} và pH 7,4, rồi thêm fumarase lấy từ tim cừu. Thỉnh thoảng ông lấy một mẫu và đo malate và fumarate [@krebs1953]. Trong hai lần thử, enzyme còn mới.

*Đối chứng.* Trong lần thứ ba, cùng chế phẩm ấy đã cất khoảng sáu ngày và mất nhiều hoạt tính. Mọi thứ khác đều như nhau.

*Kết quả.* Với enzyme mới, tỉ số là 4,34 sau hai giờ và ở giữa 4,34 và 4,52 cho tới 24 giờ. Với enzyme để lâu, nó là 2,55 sau hai giờ, 3,37 sau bốn giờ và 4,29 sau sáu giờ. Mẫu cuối cho 4,38. Trung bình của cả tám giá trị lúc đã yên là 4,42.

*Loại trừ.* Rằng enzyme đặt ra tỉ số. Khi đó enzyme mệt đã phải dừng ở một giá trị thấp hơn. Nó chỉ tới đó muộn hơn.

*Còn bỏ ngỏ.* Cả ba lần thử đều bắt đầu từ fumarate. Một phép thử chặt hơn còn bắt đầu từ malate và gặp cùng tỉ số ấy từ phía bên kia. Bảng số của bài báo này không có phép thử đó.
:::

@fig:m1-10-malate-ratio cho thấy các con số. Nếu bạn dừng enzyme mệt sau hai giờ, bạn đã ghi rằng một enzyme yếu cho ít malate hơn. Đó là một lỗi hay gặp. Một hỗn hợp chưa dừng lại thì chưa có cân bằng nào để đo.

::: figure fig:m1-10-malate-ratio {fig=m1-10-malate-ratio width=0.9 alt="Tỉ số malate trên fumarate theo thời gian tính bằng giờ. Một đường ngang đứt nét ở 4,42. Các chấm đặc của enzyme mới nằm sát đường ấy từ 2 tới 24 giờ. Các ô vuông rỗng của enzyme để lâu đi lên về phía nó: 2,55 sau hai giờ, 3,37 sau bốn giờ, 4,29 sau sáu giờ."}
Malate và fumarate với fumarase từ tim cừu, ở \qty{25}{°C} và pH 7,4. Enzyme để lâu tới cùng đường ấy muộn hơn. Đường đứt nét là trung bình lúc đã yên, 4,42. Dữ liệu từ bảng của Krebs [@krebs1953]. Mẫu cuối của ông với enzyme để lâu, 4,38, không in thời gian nên không được vẽ.
:::

::: example ex:m1-10-read-the-ratio (Như thế là bao nhiêu malate?)
Hãy đọc tỉ số của enzyme để lâu sau hai giờ: 2,55 phần malate cho mỗi phần fumarate. Khi đó malate chiếm $2.55/(2.55 + 1) = 0.718$ của toàn bộ, tức khoảng 72 phần trăm.

Lúc đã yên tỉ số là 4,42. Malate chiếm $4.42/(4.42 + 1) = 0.815$ của toàn bộ, tức khoảng 82 phần trăm.

Krebs bắt đầu với \qty{50}{mmol/L} fumarate. Lúc đã yên có $50 \times 0.815 = 40.8$ mmol/L malate, và còn lại $50 - 40.8 = 9.2$ mmol/L fumarate. Bao nhiêu enzyme cũng không lấy nổi cho bạn chín phần cuối cùng ấy.
:::

## Vì sao không thể khác được

Đây là dữ liệu cho một enzyme. Cũng có một lập luận đúng cho mọi enzyme. Giả sử có một enzyme nào đó dời được điểm dừng. Có enzyme, hỗn hợp lúc đã yên chứa nhiều malate hơn, và không có nó thì ít hơn. Khi đó bạn có thể làm thế này:

1. Giữ enzyme trong một túi trà. Treo nó vào hỗn hợp đã yên. Malate tạo thành, và nhiệt toả ra, vì phản ứng này toả nhiệt.
2. Nhấc túi ra. Bây giờ hỗn hợp có quá nhiều malate. Rồi sẽ tới lúc nó trở về điểm dừng cũ.
3. Treo túi vào lại. Malate lại tạo thành, và nhiệt lại toả ra.

Mỗi lần như thế bạn có thể chạy một động cơ nhỏ giữa hai trạng thái. Nó sẽ chạy mãi mãi mà không tiêu tốn gì. Không có động cơ nào như thế, vì nó sẽ phá vỡ các định luật về năng lượng và entropy của Tập F2, Chương 11. Vậy enzyme không thể dời điểm dừng.

::: principle prin:m1-10-equal-ends (Enzyme giữ nguyên hai đầu) {scope="mọi phản ứng và mọi chất xúc tác có mặt với lượng nhỏ và ra khỏi phản ứng mà không đổi, ở nhiệt độ và áp suất không đổi" evidence=ev:m1-10-same-rest}
Một enzyme thay đổi việc phản ứng tới cân bằng nhanh thế nào. Nó không thay đổi hằng số cân bằng hay biến thiên năng lượng tự do của phản ứng.
:::

@fig:m1-10-equal-ends cho thấy cùng điều ấy bằng hình. Con đường có enzyme có ngọn đồi thấp hơn, và hai đầu vẫn đứng ở chỗ cũ. Biến thiên năng lượng tự do $\Delta G$ là hiệu giữa hai đầu, và nó không biết bạn đã đi đường nào.

::: figure fig:m1-10-equal-ends {fig=m1-10-equal-ends width=0.9 alt="Giản đồ năng lượng với hai mức, fumarate và nước ở bên trái, malate thấp hơn một chút ở bên phải. Một ngọn đồi cao và hẹp nối chúng khi không có enzyme. Một đường màu mận thấp hơn nhiều, có fumarase, nối cùng hai mức ấy, với một chỗ lõm nhỏ trước và sau đỉnh. Một mũi tên hai đầu giữa hai mức ghi Delta G."}
Một phản ứng khi có và khi không có enzyme của nó. Chỉ ngọn đồi giữa hai đầu thay đổi. Các chỗ lõm trên đường thấp là những trạng thái mà phân tử nằm trong enzyme. Độ cao không theo tỉ lệ: ngọn đồi cao trong thực tế cao gấp nhiều lần mức chênh ở hai đầu.
:::

## Cả hai chiều cùng lúc

Một ngọn đồi thấp hơn thì thấp hơn từ cả hai phía. Fumarase cũng biến malate trở lại thành fumarate nhanh hơn, và nhanh hơn cùng một thừa số. Lúc đã yên, hai chiều chạy nhanh như nhau. Vậy tỉ số lúc đã yên là tỉ số của hai hằng số tốc độ, chiều đi chia chiều về: $K = k_\text{forward}/k_\text{back}$. Nếu $K$ giữ nguyên và một hằng số tăng một triệu lần, hằng số kia cũng phải tăng như thế.

::: example ex:m1-10-ten-times-more (Gấp mười lượng enzyme)
Hãy lấy những con số tròn bịa ra cho một lượng enzyme nhỏ. Hằng số chiều đi là \qty{0.442}{1/h} và hằng số chiều về là \qty{0.100}{1/h}. Tỉ số của chúng là 4,42, đúng như phải thế.

Hỗn hợp tiến gần điểm dừng với tổng của cả hai, $0.442 + 0.100 = 0.542$ cho mỗi giờ. Vậy đi nửa đường tới điểm dừng mất $0.693/0.542 = 1.28$ giờ.

Bây giờ thêm gấp mười lượng enzyme. Cả hai hằng số tăng mười lần, lên 4,42 và 1,00. Đi nửa đường mất $0.693/5.42 = 0.128$ giờ, tức chưa tới tám phút. Tỉ số lúc đã yên là $4.42/1.00 = 4.42$.
:::

Đây là câu trả lời cho dự đoán thứ nhất của bạn. Gấp mười enzyme cho nhiều sản phẩm hơn *trong những phút đầu*, và cùng một lượng lúc cuối.

## Tế bào lấy được nhiều hơn phần của nó bằng cách nào

Thế mà một tế bào vẫn có thể biến gần hết fumarate của nó thành malate. Enzyme kế tiếp trong chuỗi dùng malate ngay khi malate tạo thành, và phản ứng cứ chạy về một điểm dừng mà nó không tới.

Một tế bào cũng có thể đẩy một phản ứng lên dốc. Gắn một phosphate vào glucose cần năng lượng tự do. Nếu tự nó, với phosphate rời, phản ứng sẽ dừng khi hầu như chưa có sản phẩm. Hexokinase chạy một phản ứng khác, trong đó ATP cho phosphate, và tổng của hai phản ứng đi xuống dốc. Đó là [[energy-coupling|sự ghép cặp năng lượng]], và năng lượng tự do đến từ ATP. Enzyme là nơi hai phản ứng gặp nhau.

Vậy hãy tách riêng hai câu hỏi. *Nó có chạy được không, và chạy tới đâu?* Hãy hỏi năng lượng tự do. *Nó có xong trước bữa tối không?* Hãy hỏi enzyme.

::: check chk:m1-10-from-malate
Bạn bắt đầu với malate tinh khiết và thêm fumarase. Tỉ số malate trên fumarate lúc đã yên là bao nhiêu?
:::

::: check chk:m1-10-only-one-way
Một nhãn hàng viết: "Enzyme của chúng tôi tăng tốc phản ứng thuận và để nguyên phản ứng nghịch." Vì sao điều này không thể đúng?
:::

::: check chk:m1-10-stopped-too-early
Trong một phép thử, enzyme A cho tỉ số 3 sau một giờ và enzyme B cho tỉ số 1. Một bạn cùng lớp nói A có cân bằng tốt hơn. Bạn đòi xem thêm điều gì?
:::
