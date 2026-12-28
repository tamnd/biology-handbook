---
title: 132 lần nhân đôi
source: content/F1-biology-by-the-numbers/12-growth/03-the-132-doublings.md
source_hash: 7a4cf32f
translator: agent:f1-ch12
reviewed_by: ""
---

Giờ hãy áp số học lên câu hỏi. Một tế bào sẽ lớn lên, bằng nhân đôi, cho đến khi khối tế bào bằng khối lượng Trái Đất. Câu hỏi là điều đó mất bao nhiêu lần nhân đôi, và rồi bao lâu.

Số lần nhân đôi theo ra từ quy tắc $N = N_0 \, 2^n$, đọc cho khối lượng thay vì số đếm. Một tế bào có khối lượng khoảng $m_0 = 10^{-15}$ kilôgam. Trái Đất có khối lượng khoảng $M = 6 \times 10^{24}$ kilôgam [@milo2015]. Sau $n$ lần nhân đôi khối lượng là $m_0 \, 2^n$, và bạn muốn nó đạt tới $M$, nên

$$ 2^n = \frac{M}{m_0} = \frac{6 \times 10^{24}}{10^{-15}} = 6 \times 10^{39}. $$

Khoảng cách phải vượt là một hệ số $6 \times 10^{39}$. Để đổi nó thành một số lần nhân đôi, đếm theo khối mười. Mười lần nhân đôi cho một hệ số khoảng một nghìn, nên mỗi khối mười phủ được ba lũy thừa của mười. Khoảng cách là khoảng 39,8 lũy thừa của mười, tức khoảng 13 khối mười lần nhân đôi, nên quanh 130 lần nhân đôi. Con số chính xác dùng lôgarit.

::: estimate est:f1-12-earth-doublings (Bao nhiêu lần nhân đôi để tới khối lượng Trái Đất?)
Khối lượng sau $n$ lần nhân đôi đạt khối lượng Trái Đất khi $2^n = M / m_0 = 6 \times 10^{39}$. Lấy lôgarit cơ số hai:

$$ n = \log_2\!\left(6 \times 10^{39}\right) = \frac{\log_{10}\!\left(6 \times 10^{39}\right)}{\log_{10} 2} = \frac{39.8}{0.301} \approx 132. $$

Vậy 132 lần nhân đôi đưa một con vi khuẩn đơn độc từ một tế bào lên khối lượng của cả Trái Đất. Khoảng cách trông không tưởng nổi, bốn mươi lũy thừa của mười, thế mà nhân đôi vượt nó trong 132 bước.
:::

Con số 132 ấy là tim của chương, và nó đáng một cái nhìn thứ hai. Bốn mươi lũy thừa của mười, hệ số giữa một con vi khuẩn và một hành tinh, cảm thấy như một khoảng cách mà không lượng kiên nhẫn nào phủ nổi. Thế mà nhân đôi vượt nó trong 132 bước, vì mỗi bước không phải một phép cộng mà là một phép nhân, và phép nhân nuốt các lũy thừa của mười theo khối. Khoảng cách chỉ rộng trên một thang thẳng. Đếm theo lần nhân đôi, cách thật thà để đếm tăng trưởng nhân, Trái Đất chỉ là 132 bước khỏi một tế bào đơn độc.

Giờ tới thời gian. Mỗi lần nhân đôi là một thời gian nhân đôi, 20 phút, nên 132 lần nhân đôi mất

$$ t = n \, t_d = 132 \times \qty{20}{min} = \qty{2640}{min}. $$

::: estimate est:f1-12-earth-time (132 lần nhân đôi dài bao lâu?)
Ở 20 phút một lần nhân đôi, 132 lần nhân đôi mất

$$ t = 132 \times \qty{20}{min} = \qty{2640}{min} = \qty{44}{h} \approx 1.8 \text{ ngày}. $$

Vậy một con vi khuẩn đơn độc, nhân đôi mỗi 20 phút không bị chặn, sẽ tạo ra một khối tế bào nặng bằng Trái Đất trong khoảng 44 giờ, chưa đầy hai ngày. Câu trả lời nghe phi lí cho câu hỏi hai ngày là có.
:::

@fig:f1-12-doublings-to-earth vẽ cú leo. Trục khối lượng là trục lôgarit, nên mỗi khối mười lần nhân đôi nâng đường lên cùng một độ cao, một hệ số khoảng một nghìn, và cú leo là một đường thẳng. Những khối lượng quen thuộc đánh dấu chặng đường: một hạt cát, một gam, một con người, một ngọn núi, Trái Đất. Sau 30 lần nhân đôi, tức 10 giờ, cục tế bào có khối lượng của một hạt cát. Đến 40 lần nhân đôi nó khoảng một gam, khối lượng của một đồng xu nhỏ, sau hơn nửa ngày lớn lên. Rồi phần còn lại tới trong một cú vọt: từ một gam lên tới Trái Đất là 92 lần nhân đôi cuối, chưa đầy một ngày rưỡi. Phần lớn khối lượng đến ở cuối, vì mỗi lần nhân đôi thêm nhiều khối lượng bằng tất cả những gì đã lớn ra cho tới đó.

::: figure fig:f1-12-doublings-to-earth {fig=f1-12-doublings-to-earth width=0.9 alt="Một biểu đồ với số lần nhân đôi từ không đến một trăm ba mươi hai trên trục ngang và khối lượng của cục tế bào tính bằng kilôgam trên trục đứng lôgarit, từ mười mũ trừ mười lăm lên đến mười mũ hai mươi lăm. Một đường thẳng leo đều từ góc dưới bên trái lên góc trên bên phải. Các điểm trên đường được đánh dấu: một tế bào ở không lần nhân đôi, một hạt cát ở ba mươi, một gam ở bốn mươi, một con người ở khoảng năm mươi sáu, một ngọn núi ở một trăm, và Trái Đất ở một trăm ba mươi hai. Cú leo thẳng trên trục lôgarit cho thấy mỗi khối lần nhân đôi nhân khối lượng lên cùng một hệ số."}
Khối lượng của một cục tế bào bắt đầu từ một tế bào và nhân đôi không bị chặn. Trên trục lôgarit sự tăng trưởng là một đường thẳng, từ một tế bào ở $10^{-15}$ kilôgam đến Trái Đất ở $6 \times 10^{24}$ kilôgam sau 132 lần nhân đôi. Ở 20 phút một lần nhân đôi, cả cú leo mất 44 giờ.
:::

Độ lớn của kết quả đáng thêm một phép so sánh, vì 44 giờ ngắn đến thế. Một con người mất khoảng chín tháng để nuôi một em bé từ một tế bào, và em bé đó nặng vài kilôgam. Cũng 44 giờ đó, thứ sẽ, trên giấy, nuôi một con vi khuẩn lên khối lượng Trái Đất, sẽ không đưa một phôi người qua một cụm tế bào nhỏ. Khác biệt là thời gian nhân đôi và không gì khác: 20 phút so với khoảng một ngày. Rút ngắn thời gian nhân đôi và cú mất kiểm soát tới sớm hơn; chỉ một con số đó đặt ra cả nhịp, như @sec:doubling-time-and-rate làm cho chính xác.

Vậy số học đã xong và câu trả lời đứng vững: có, trong chưa đầy hai ngày, trên giấy. Chữ trên giấy mang sức nặng, vì tất nhiên không con vi khuẩn nào từng làm được điều này, và không con nào sẽ bao giờ. @sec:why-it-never-happens nói về khoảng cách giữa trang giấy và thế giới, và nó dạy được nhiều như chính phép tính.

::: check chk:f1-12-132
Hãy chỉ ra rằng đạt tới khối lượng Trái Đất từ một con vi khuẩn mất khoảng 132 lần nhân đôi. Bạn chia hai con số nào để được hệ số khối lượng, và bạn đổi hệ số đó thành một số lần nhân đôi thế nào?
:::

::: check chk:f1-12-44-hours
Đổi 132 lần nhân đôi thành một thời gian ở thời gian nhân đôi 20 phút. Vì sao phần lớn khối lượng cuối xuất hiện ở chặng cuối của cú leo chứ không trải đều khắp nó?
:::
