---
title: Không phải nước loãng
source: content/F1-biology-by-the-numbers/06-crowds/01-not-dilute-water.md
source_hash: 88e11251
translator: agent:f1-ch06
reviewed_by: ""
---

Một nhà hoá học nghiên cứu một enzyme sẽ hoà nó vào một ống dung dịch đệm. Enzyme nằm ở khoảng 1 đến \qty{10}{g/L}, một chất lỏng trong mà bạn có thể đọc chữ xuyên qua. Dễ nghĩ rằng bên trong một tế bào cũng vậy, chỉ nhỏ hơn: một túi nước với vài phân tử trôi dạt bên trong. Phép đo của Zimmerman và Trach cho thấy điều ngược lại. Các đại phân tử bên trong *E. coli*, protein và axit nucleic gộp lại, lên tới \qty{300}{} đến \qty{400}{g/L} [@zimmerman1991]. Đó là gấp một trăm lần thứ nước loãng trong ống nghiệm, và đặc như thạch cứng.

::: figure fig:f1-06-concentration {fig=f1-06-concentration width=0.85 alt="Một biểu đồ với trục nồng độ theo thang lôgarit tính bằng gam trên lít, đánh dấu ở 1, 10, 100 và 1000. Hai thanh ngang. Thanh trên, một ống nghiệm phòng thí nghiệm, chạy từ 1 đến 10 gam trên lít. Thanh dưới, bên trong một tế bào, chạy từ khoảng 100 đến 400 gam trên lít và được vẽ dày và đậm. Khoảng cách giữa hai thanh là khoảng một trăm lần, cho thấy bên trong một tế bào cô đặc hơn nhiều so với các dung dịch mà phòng thí nghiệm dùng."}
Nồng độ đại phân tử trong một ống nghiệm phòng thí nghiệm và bên trong một tế bào, trên một trục tăng theo thừa số mười. Tế bào giữ các phân tử lớn của nó cô đặc gấp khoảng một trăm lần so với một dung dịch phòng thí nghiệm thông thường. Giá trị của tế bào từ [@zimmerman1991].
:::

Con số ấy từ đâu ra? Nó không phải một lần đọc mà là một phép cộng. Bạn lấy khối lượng khô của một tế bào, khoảng \qty{0.3}{pg} cho một *E. coli*, chia nó thành protein, RNA và DNA, rồi chia mỗi phần cho thể tích của tế bào, khoảng \qty{1}{\micro m^3} [@milo2015]. Protein là phần lớn nhất, riêng nó đã khoảng \qty{200}{g/L}; RNA, phần lớn nằm trong các ribosome, góp hầu hết phần còn lại. Đáp án trung thực là một khoảng, không phải một con số duy nhất, bởi lượng nước và thể tích đều thay đổi khi một tế bào lớn lên. Viết dưới dạng một [[honest-range]], nồng độ đại phân tử của một tế bào đang lớn là khoảng \qty{200}{} đến \qty{400}{g/L}.

::: evidence ev:f1-06-concentration (Các đại phân tử bên trong một tế bào cô đặc đến đâu?)
*Câu hỏi.* Tổng nồng độ protein và RNA bên trong một vi khuẩn sống là bao nhiêu, đo được chứ không phải đoán?

*Phương pháp.* Zimmerman và Trach nuôi *E. coli*, đo khối lượng protein, RNA và DNA trong một số tế bào đã biết, và đo thể tích nước bên trong các tế bào đó. Họ chia mỗi khối lượng cho thể tích tế bào để có một nồng độ [@zimmerman1991].

*Đối chứng.* Họ đo thể tích tế bào bằng hai cách, và họ tách nước bên trong các tế bào khỏi nước quanh chúng, để nồng độ là cho bên trong tế bào chứ không phải cả dịch huyền phù.

*Kết quả.* Protein và RNA gộp lại lên tới khoảng \qty{300}{} đến \qty{400}{g/L}, lấp đầy một phần năm đến một phần ba thể tích tế bào. Đây là một đến hai bậc độ lớn trên các dung dịch dùng để nghiên cứu cùng những phân tử ấy trong một ống nghiệm.

*Loại trừ.* Nó loại trừ bức tranh tế bào chất như nước loãng với một ít thứ hoà tan trong đó. Bên trong một tế bào là một hỗn hợp cô đặc.

*Còn bỏ ngỏ.* Con số chính xác thay đổi theo tốc độ sinh trưởng và loại tế bào, nên phép đo cho một khoảng ứng với một điều kiện, chứ không phải một con số cố định cho mọi tế bào.
:::

Nồng độ theo khối lượng chỉ là một nửa bức tranh. Theo phép đếm, các phân tử nhỏ thắng dễ dàng. Một ước lượng ngắn cho thấy khoảng cách ấy, và nó dùng cùng công cụ như [[molecules-per-cell>]] ở Chương 5: một nồng độ nhân với hằng số Avogadro cho một con số trong mỗi lít.

::: estimate est:f1-06-water-per-protein (Bao nhiêu phân tử nước bao quanh một protein?)
Một tế bào khoảng 70 phần trăm là nước, nên nước khoảng \qty{700}{g/L}. Một mol nước là \qty{18}{g}, nên số phân tử nước trong một lít là
$$ n_\mathrm{w} = \frac{\qty{700}{g/L}}{\qty{18}{g/mol}} \times \qty{6.0e23}{1/mol} \approx \qty{2.3e25}{1/L}. $$
Protein khoảng \qty{200}{g/L}, và một protein vi khuẩn trung bình khoảng \qty{30000}{g/mol}, nên
$$ n_\mathrm{p} = \frac{\qty{200}{g/L}}{\qty{30000}{g/mol}} \times \qty{6.0e23}{1/mol} \approx \qty{4e21}{1/L}. $$
Tỉ số của hai phép đếm là
$$ \frac{n_\mathrm{w}}{n_\mathrm{p}} \approx \frac{\qty{2.3e25}{1/L}}{\qty{4e21}{1/L}} \approx \qty{6e3}{}. $$
Khoảng sáu nghìn phân tử nước cho mỗi protein, xê xích vài nghìn. Theo phép đếm, nước áp đảo protein, nhưng mỗi protein khổng lồ, nên theo khối lượng hai bên xấp xỉ nhau. Đây là lí do một tế bào vừa chủ yếu là nước vừa chen chúc chặt chẽ cùng một lúc: hai câu nói đếm hai thứ khác nhau.
:::

Vậy là hai câu đúng nằm cạnh nhau. Đếm từng cái một, tế bào gần như toàn nước. Cân lên, hay đo bằng chỗ nó chiếm, tế bào là một đám đông dày đặc các phân tử lớn. Mục sau biến nồng độ thành phần thể tích mà đám đông lấp đầy, và phần ấy mới là thứ thay đổi cách một tế bào vận hành.

::: check chk:f1-06-tube-vs-cell
Một nhà hoá học nghiên cứu một enzyme ở \qty{5}{g/L} trong một ống nghiệm. Bên trong một tế bào, các đại phân tử ở khoảng \qty{350}{g/L}. Tế bào cô đặc hơn khoảng bao nhiêu lần, và vì sao điều này quan trọng với một phản ứng mà nhà hoá học đo thời gian trong ống nghiệm?
:::

::: check chk:f1-06-both-true
"Một tế bào chủ yếu là nước." "Một tế bào là một đám đông dày đặc các phân tử." Dùng @est:f1-06-water-per-protein, hãy giải thích làm sao cả hai câu đều đúng cùng một lúc.
:::
