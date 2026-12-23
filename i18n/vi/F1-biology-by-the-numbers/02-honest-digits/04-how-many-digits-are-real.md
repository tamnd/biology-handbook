---
title: Bao nhiêu chữ số là thật
source: content/F1-biology-by-the-numbers/02-honest-digits/04-how-many-digits-are-real.md
source_hash: 9deadf0b
translator: agent:f1-ch02
reviewed_by: ""
---

Lấy một cái thước chia tới milimét và đo một hạt giống. Đầu của nó rơi vào giữa vạch 7 và vạch 8 của dấu xentimét, qua vạch 4 mm, hơi thiếu vạch 5. Bạn viết \qty{7.4}{mm}, và có lẽ \qty{7.45}{mm} nếu mắt bạn tốt. Hãy xem mỗi chữ số đang làm gì, trong @fig:f1-02-ruler. Số 7 là chắc chắn: đầu hạt rõ ràng qua vạch 7 mm. Số 4 gần như chắc chắn: nó qua vạch 4. Nhưng chữ số cuối, số 5 trong 7,45, bạn đã không đọc; bạn đoán nó, bằng mắt, trong khe giữa hai vạch. Nó là chữ số duy nhất không chắc. Và con số dừng ở đó. Bạn không thể viết \qty{7.453}{mm}: không có gì trên thước, và không có gì trong mắt bạn, cố định một số 3 ở vị trí thứ ba. Viết nó ra sẽ là bịa đặt.

::: figure fig:f1-02-ruler {fig=f1-02-ruler width=0.9 alt="Một cái thước chia tới milimét với một hạt giống nằm dọc theo nó. Đầu trái của hạt ở số không. Đầu phải rơi vào giữa vạch 7 và 8 milimét, hơi dưới nửa khe. Ba chú thích chỉ vào số đọc bảy phẩy bốn lăm milimét: số 7 ghi là chắc chắn, số 4 ghi là chắc chắn, và số 5 cuối ghi là ước lượng bằng mắt, với các chữ số sau nó bị gạch bỏ vì không thật."}
Đọc một độ dài tới giới hạn của thước. Các chữ số tới vạch cuối là chắc chắn; chữ số cuối cùng được ước lượng trong khe giữa các vạch; không có chữ số nào sau đó. Các chữ số mà một phép đo được phép có gọi là các chữ số có nghĩa của nó.
:::

Điều này cho ý tưởng trung tâm của chương.

::: definition def:f1-02-significant-figures (Chữ số có nghĩa)
**Chữ số có nghĩa** của một con số đo được là các chữ số mang thông tin thật về giá trị: tất cả các chữ số chắc chắn, cộng một chữ số cuối cùng được ước lượng. Các số không viết ra chỉ để đặt dấu thập phân, như các số không đứng đầu trong \qty{0.004}{m}, không được tính; chúng định vị con số nhưng không nói gì mới về nó. Số đếm các chữ số có nghĩa nói giá trị được biết tốt chừng nào: càng nhiều chữ số, phép đo càng chặt.
:::

Vậy \qty{7.45}{mm} có ba chữ số có nghĩa, và \qty{7.4}{mm} có hai. Số đọc \qty{0.00745}{m} là cùng phép đo tính bằng mét và vẫn có ba chữ số có nghĩa: ba số không sau dấu phẩy chỉ dời dấu thập phân, chúng không phải tri thức về hạt giống. Viết theo lối khoa học thì các chữ số nổi rõ, không có số không nào để tranh cãi: $\qty{7.45e-3}{m}$, ba chữ số, không hơn.

Lối viết khoa học cũng cứu ta khỏi một chỗ nhập nhằng cũ. Viết "300" và không ai nói được bạn có ý mấy chữ số của nó. Bạn đã đếm đúng ba trăm, hay bạn đã đo một cái gì đó và làm tròn tới trăm gần nhất, sao cho bất cứ gì từ 250 tới 350 cũng đã được viết là "300"? Con số trơ trọi không nói được. Trong sách này một số 300 trơn khẳng định chỉ chữ số đầu của nó, một chữ số có nghĩa: nó nói "ba trăm, xê xích". Nếu bạn quả biết giá trị tới ba chữ số, tới đơn vị gần nhất, bạn phải nói thế, và lối viết khoa học cho phép: $\qty{3e2}{}$ là một chữ số, $\qty{3.0e2}{}$ là hai, $\qty{3.00e2}{}$ là ba. Các số không đứng cuối sau dấu phẩy không phải trang trí; mỗi số là một khẳng định rằng bạn đã đo vị trí đó và thấy một số không.

Các chữ số cũng chi phối phép tính. Khi bạn kết hợp các con số đo được, đáp số không thể sắc hơn con số thô nhất đi vào nó. Nếu bạn nhân một độ dài biết tới hai chữ số với một độ dài biết tới bốn chữ số, đáp số đáng có hai chữ số, không phải bốn: đầu vào yếu nhất đặt độ chính xác, vì một sợi xích không mạnh hơn mắt yếu nhất của nó. Một cái máy tính sẽ vui vẻ trao bạn mười chữ số; gần hết chúng là của máy tính, không phải của phép đo, và bạn phải vứt chúng đi.

::: example ex:f1-02-round-the-product (Mắt xích yếu nhất đặt các chữ số)
Một mảnh da ao hình chữ nhật dài \qty{2.3}{mm}, hai chữ số, và rộng \qty{1.52}{mm}, ba chữ số. Diện tích của nó, lấy thẳng từ máy tính, là
$$ 2.3 \times 1.52 = 3.496\ \mathrm{mm^2}. $$
Nhưng độ dài chỉ có hai chữ số, nên diện tích đáng có chỉ hai:
$$ \text{diện tích} = \qty{3.5}{mm^2}. $$
Các chữ số "96" ở cuối sinh ra từ số 1,52 sắc nhưng bị bóp nghẹt bởi số 2,3 thô; chúng khẳng định một tri thức mà phép đo không có, nên ta bỏ chúng.
:::

Giờ hãy trở lại hai số đếm tế bào. Con số năm 2013, 37,2 nghìn tỉ, viết với ba chữ số có nghĩa. Để ba chữ số đó là thật, số đếm phải được biết tới khoảng một phần trăm. Nó không thế: như ta đã thấy, nó dựa vào hồng cầu, đếm từ một giọt máu và một tổng lượng máu thô, và tốt tới mười hay hai mươi phần trăm là cùng. Một con số tốt tới hai mươi phần trăm chỉ được biết tới một chữ số có nghĩa. Dạng trung thực của nó là $3 \times 10^{13}$, ba mươi nghìn tỉ: một chữ số, cái ta tin, và độ lớn. Phần "7,2" trong 37,2 không phải một phép đo; nó là đầu ra cuối cùng, không chắc, của một phép cộng dài, trang điểm cho giống ba chữ số vững. Viết theo lối đó là cái lỗi mà chương này chống lại. Nó gọi là độ chính xác giả: nhiều chữ số hơn tri thức đằng sau chúng.

Cách chữa không phải chối bỏ mọi thông tin đã mất mà đặt nó vào chỗ của nó: không phải trong các chữ số thêm, mà trong một khoảng. Đó là @sec:a-range-not-a-point.

::: check chk:f1-02-count-figures
Mỗi số sau có bao nhiêu chữ số có nghĩa: \qty{37.2}{}; \qty{30}{} viết trơn; \qty{3.00e13}{}; \qty{0.0040}{m}?
:::

::: check chk:f1-02-round-it
Bạn đo một tế bào ngang \qty{12}{\micro m}, hai chữ số, và một cái nhân ngang \qty{5.8}{\micro m}, hai chữ số. Bạn muốn tỉ số tế bào trên nhân. Máy tính nói 2,0689655. Bạn nên giữ bao nhiêu chữ số, và đáp số là bao nhiêu?
:::

::: check chk:f1-02-false-precision
Một báo cáo cho khối lượng của một vi khuẩn đơn là \qty{9.5}{pg}, nhưng phương pháp dùng chỉ phân biệt được các khối lượng tới trong vòng một hệ số hai. Bao nhiêu chữ số đó là thật, và khối lượng nên được viết thế nào?
:::
