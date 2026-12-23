---
title: Lũy thừa của mười
source: content/F1-biology-by-the-numbers/01-the-ladder-of-sizes/02-powers-of-ten.md
source_hash: 9287fb38
translator: agent:f1-ch01
reviewed_by: ""
---

Mỗi nấc của [[ladder-of-sizes|thang kích thước]] là mười lần nấc dưới nó, nên cách gọi nhanh một nấc là một lũy thừa của mười. Con số $10^3$ nghĩa là mười nhân với chính nó ba lần, tức một nghìn. Con số nhỏ nâng lên, số mũ, đếm các bước lên từ một. Vậy $10^6$ là một triệu, sáu nấc lên, và $10^{-9}$ là một phần nghìn triệu, chín nấc xuống. Một nanômét là $10^{-9}$ của một mét, và một micrômét là $10^{-6}$ của một mét. Số mũ là số nấc, và đó là tất cả những gì bạn cần để đọc cái thang.

Các lũy thừa của mười nhân với nhau bằng cách cộng các số mũ. Mười nấc lên rồi thêm ba nữa là mười ba nấc lên: $10^{10} \times 10^3 = 10^{13}$. Đây là lí do cái thang mạnh đến thế. Vài bước phủ một dải rộng mênh mông, vì các bước nhân với nhau thay vì cộng. Boeke chỉ cần bốn mươi bước để băng từ nguyên tử đến các thiên hà, một dải mà không phép cộng nào với tới. Điều tương tự đúng cho sự sống: từ phân tử nhỏ nhất đến con cá voi lớn nhất là khoảng mười một bước, và mười một bước của mười là một hệ số một trăm nghìn triệu.

::: definition def:f1-01-order-of-magnitude (Bậc độ lớn)
**Bậc độ lớn** của một con số là lũy thừa của mười gần nó nhất: cái nấc của thang kích thước mà nó ngồi lên. Hai con số có cùng bậc độ lớn khi con này nhỏ hơn khoảng mười lần con kia. Cho một con số tới bậc độ lớn gần nhất là nói nó gần lũy thừa nào của mười, và không hơn.
:::

Vậy *E. coli* ở \qty{2}{\micro m} và một tế bào động vật ở \qty{15}{\micro m} có cùng bậc độ lớn: cả hai đều gần \qty{10}{\micro m}, và 15 nhỏ hơn mười lần 2. Một vi khuẩn ở \qty{2}{\micro m} và một con mèo ở \qty{0.5}{m} thì không: chúng cách nhau hơn năm bậc độ lớn. Khi bạn ước lượng, bậc độ lớn là điều đầu tiên cần cho đúng. Một đáp số nêu đúng lũy thừa của mười đã là hữu ích, ngay cả khi chữ số dẫn đầu sai.

Để làm việc theo các bậc độ lớn bạn vẽ chúng trên một thang đặc biệt. @fig:f1-01-log-axis là một cái thước ghi vạch theo lũy thừa của mười, với 1, 10, 100 và 1000 đặt cách nhau cùng một khoảng. Đây là một thang logarit. Trên nó, các bước bằng nhau là các hệ số bằng nhau, không phải các lượng bằng nhau, nên khoảng từ 1 đến 10 rộng bằng khoảng từ 100 đến 1000, dù một khoảng cộng thêm 9 còn khoảng kia cộng thêm 900. Thang kích thước là một thang logarit dựng đứng.

::: figure fig:f1-01-log-axis {fig=f1-01-log-axis width=0.95 alt="Một cái thước ngang ghi vạch theo lũy thừa của mười: 1, 10, 100 và 1000, mỗi vạch cách nhau cùng một khoảng, với các vạch mờ hơn cho các số ở giữa. Các bước bằng nhau là các hệ số mười bằng nhau. Dưới thước, một phỏng đoán thấp 10 và một phỏng đoán cao 100 được đánh dấu, và điểm giữa của chúng trên thước được ghi nhãn là trung bình nhân, khoảng 30. Một trung bình cộng 55 được vẽ lệch sang bên như điểm giữa sai, nằm hẳn về bên phải của 30."}
Một cái thước của lũy thừa của mười. Các bước bằng nhau là các hệ số bằng nhau. Điểm giữa của một phỏng đoán thấp 10 và một phỏng đoán cao 100 nằm ở trung bình nhân của chúng, khoảng 30, không phải ở trung bình cộng 55.
:::

Hãy nhìn các dấu thấp và cao dưới thước. Một phỏng đoán thấp 10 và một phỏng đoán cao 100 có điểm giữa trên thang logarit không nằm ở 55, trung bình cộng, mà ở khoảng 30. Điểm giữa đó là trung bình nhân, căn bậc hai của tích: $\sqrt{10 \times 100} \approx 32$. Trung bình nhân là điểm giữa trung thực của một khoảng trải qua các hệ số [[honest-range>|khoảng trung thực]], vì trên một thang của các hệ số nó nằm ở chính giữa hai đầu. Khi bạn phỏng đoán một đại lượng với một giới hạn thấp và một giới hạn cao, trung bình nhân [[geometric-mean>|trung bình nhân]] là giá trị đơn tốt nhất của bạn. Ước lượng tiếp theo cho thấy nó hoạt động.

::: estimate est:f1-01-cells-in-a-body (Một người có bao nhiêu tế bào?)
Nêu hai thừa số: thể tích của cơ thể, và thể tích của một tế bào. Chia thừa số đầu cho thừa số sau để đếm các tế bào. Một người \qty{70}{kg} có khối lượng riêng gần bằng nước, nên thể tích cơ thể là
$$ V_\mathrm{body} = \frac{m}{\rho} = \frac{\qty{70}{kg}}{\qty{1000}{kg/m^3}} = \qty{0.07}{m^3}. $$
Một tế bào khó định rõ hơn, nên hãy phỏng đoán một giới hạn thấp và một giới hạn cao. Một tế bào cơ thể nhỏ rộng khoảng \qty{5}{\micro m}, và một tế bào lớn khoảng \qty{20}{\micro m}. Lấy trung bình nhân của hai giá trị làm cạnh của một tế bào điển hình:
$$ L = \sqrt{\qty{5}{\micro m} \times \qty{20}{\micro m}} = \qty{10}{\micro m}. $$
Coi tế bào như một hình lập phương cạnh ấy, nên thể tích của nó là
$$ V_\mathrm{cell} = L^3 = \qty{1000}{\micro m^3}. $$
Số tế bào khi đó là
$$ N = \frac{\qty{0.07}{m^3}}{\qty{1000}{\micro m^3}} = \qty{7e13}{}. $$
Khoảng bảy mươi nghìn tỉ. Con số đếm cẩn thận, bỏ đi nước và mỡ giữa các tế bào và gán trọng số cho mỗi loại theo kích thước thật của nó, là khoảng \qty{3e13}{} [@sender2016]. Phỏng đoán nhanh của ta cao hơn khoảng một hệ số hai. Với một đáp số dựng từ hai thừa số thô, đó là một kết quả tốt: bậc độ lớn, $10^{13}$, là đúng. Chương 11 kể con số đếm cẩn thận được làm ra thế nào.
:::

Đó là hình dạng của mọi ước lượng trong tập sách này. Nêu các thừa số, phỏng đoán mỗi thừa số với một giới hạn thấp và một giới hạn cao, lấy trung bình nhân, nhân lên, rồi hỏi đáp số có thể sai đến đâu. Thang kích thước và các lũy thừa của mười là khung đếm khiến điều đó hoạt động.

::: check chk:f1-01-same-order
Một ribosome khoảng \qty{25}{nm} và một virus khoảng \qty{100}{nm}. Chúng có cùng bậc độ lớn không? Hãy nói vì sao.
:::

::: check chk:f1-01-add-exponents
Hãy viết \qty{2}{\micro m} và \qty{30}{m} thành lũy thừa của mười theo mét. Khoảng bao nhiêu bậc độ lớn ngăn cách một vi khuẩn \qty{2}{\micro m} với một con cá voi \qty{30}{m}?
:::

::: check chk:f1-01-geometric-middle
Phỏng đoán thấp của bạn cho một con số là 100 và phỏng đoán cao là 10,000. Trung bình cộng của hai số là bao nhiêu, và trung bình nhân của chúng là bao nhiêu? Cái nào là điểm giữa trung thực trên một thang của các hệ số?
:::
