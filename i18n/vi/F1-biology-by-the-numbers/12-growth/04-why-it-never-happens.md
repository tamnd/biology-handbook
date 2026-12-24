---
title: Vì sao nó không bao giờ xảy ra
source: content/F1-biology-by-the-numbers/12-growth/04-why-it-never-happens.md
source_hash: 4e37048d
translator: agent:f1-ch12
reviewed_by: ""
---

Không con vi khuẩn nào từng lớn lên tới khối lượng Trái Đất, và không con nào sẽ bao giờ. Số học của @sec:the-132-doublings đúng, thế mà thế giới không bao giờ để nó chạy. Lí do không phải một lí do mà là cả một bức tường lí do, và tất cả chúng tới từ lâu trước lần nhân đôi thứ 132. Mục này gọi tên chúng và đặt số lên cái cắn trước nhất.

Giới hạn thứ nhất là thức ăn. Để làm một kilôgam vi khuẩn bạn cần khoảng một kilôgam thức ăn, cácbon và nitơ và phần còn lại, dựng vào tế bào mới. Để làm $6 \times 10^{24}$ kilôgam vi khuẩn, khối lượng Trái Đất, bạn sẽ cần khoảng khối lượng đó của thức ăn. Chẳng đâu có gần được chừng ấy. Tất cả vật chất sống trên Trái Đất cộng lại giữ khoảng $5 \times 10^{14}$ kilôgam cácbon, và ngay cả cả đại dương với không khí với vỏ đất cũng không thể biến thành thức ăn cho tế bào. Cục tế bào đang lớn ăn trụi quanh nó trong ngày đầu rồi không thể thêm một tế bào nào nữa, vì chẳng còn gì để dựng một tế bào từ đó.

::: estimate est:f1-12-flask (Bao nhiêu lần nhân đôi trước khi một cái bình cạn kiệt?)
Một mẻ nuôi *E. coli* đậm đặc giữ khoảng $10^{9}$ tế bào trong mỗi mililít trước khi nó ngừng lớn. Một bình một lít là $\qty{1000}{mL}$, nên nó giữ khoảng

$$ 10^{9} \text{ tế bào/mL} \times \qty{1000}{mL} = 10^{12} \text{ tế bào} $$

khi đầy. Khởi từ một tế bào, số lần nhân đôi để đạt $10^{12}$ là $n = \log_2 10^{12} \approx 40$, vì $2^{40} \approx 10^{12}$. Vậy một bình thức ăn dồi dào đưa một tế bào đơn độc qua chỉ khoảng 40 lần nhân đôi, chứ không phải 132, rồi thức ăn hết và tăng trưởng dừng. Bốn mươi lần nhân đôi là khoảng 13 giờ ở 20 phút mỗi lần, một đêm.
:::

Giới hạn thứ hai là chất thải. Một mẻ nuôi đang lớn không chỉ lấy thức ăn vào, nó thải chất thải ra: axit, điôxít cácbon, và nhiệt. Các axit hạ pH xuống cho đến khi tế bào không còn làm việc được, điôxít cácbon và các sản phẩm khác dồn lại, và trong một mẻ nuôi chật kín nhiệt của tất cả hóa học đó không có chỗ nào để đi. Một tế bào trong đám đông bị đầu độc bởi hàng xóm của nó và bởi chính nó. Từ lâu trước khi thức ăn hết, nước nuôi đã chua đủ để chặn tăng trưởng lại.

Giới hạn thứ ba là chỗ chứa và nguồn cấp. Chương 7 cho thấy một tế bào sống nhờ bề mặt của nó, lấy thức ăn vào và đẩy chất thải ra qua đó, và Chương 8 cho thấy khuếch tán chỉ chở phân tử nhanh qua những quãng rất bé. Nhồi tế bào dày lại và mỗi tế bào ngồi trong một lớp vỏ chất lỏng tù, đã bị vét sạch, mà thức ăn tươi không với tới đủ nhanh. Cục tế bào có thể có thức ăn ở mép mà đói ở giữa. Một quả cầu tế bào cỡ một hạt đậu đã quá dày để khuếch tán nuôi được phần giữa của nó, đó là vì sao các khuẩn lạc thật giữ mình mỏng hay rỗng.

Vậy đường cong thật của tăng trưởng không phải cú lên mất kiểm soát của câu hỏi mở đầu. Nó có ba hồi. Trước hết một cú lên tự do, khi thức ăn dồi dào và tế bào nhân đôi theo lịch nhanh nhất của chúng, thứ mà trên một trục lôgarit là cú leo thẳng của @sec:what-doubling-means. Rồi một cú bẻ, khi thức ăn thưa đi và chất thải dồn lại và các lần nhân đôi tới chậm hơn và chậm hơn. Rồi một đỉnh bằng, khi sinh cân với tử và con số giữ đều ở mức nhiều nhất cái bình chở được. Con số này, trần đặt ra bởi thức ăn và chỗ, là sức chứa. Tăng trưởng lên tự do rồi bằng phẳng lại ở một trần là [[logistic-growth>]], và đường cong hình chữ S của nó là một trong những hình dáng thường gặp nhất trong toàn sinh học.

::: figure fig:f1-12-logistic-vs-exponential {fig=f1-12-logistic-vs-exponential width=0.85 alt="Một biểu đồ số tế bào theo thời gian, với hai đường cong từ cùng một điểm khởi ở dưới bên trái. Một đường, ghi mũ, câu trả lời trên giấy, lên ngày càng dốc và chạy ra khỏi đỉnh biểu đồ. Đường kia, ghi logistic, mẻ nuôi thật, bám sát đường đầu lúc khởi, rồi bẻ cong và bằng phẳng thành một đường ngang gần đỉnh, ghi sức chứa bằng một đường ngang nét đứt. Một mũi tên đánh dấu nơi hai đường tách ra, ghi thức ăn thiếu, chất thải dồn lại. Bức tranh cho thấy tăng trưởng thật chỉ bám đường mất kiểm soát lúc khởi rồi bằng phẳng lại ở một trần đặt ra bởi thức ăn và chỗ."}
Hai đường cong từ một điểm khởi. Đường dốc là câu trả lời mũ của câu hỏi mở đầu, chạy ra khỏi biểu đồ. Đường hình chữ S là một mẻ nuôi thật: nó bám cú lên mũ lúc đầu, khi thức ăn dồi dào, rồi bẻ cong và bằng phẳng ở sức chứa, trần đặt ra bởi thức ăn, chất thải và chỗ. Tăng trưởng thật là logistic, không phải mũ, một khi các giới hạn cắn vào.
:::

Verhulst vẽ đường cong này năm 1838 như một câu trả lời cho Malthus [@verhulst1838]. Malthus chỉ thấy cú lên tự do và cái đói mà nó phải mang tới; Verhulst thêm cái trần, điểm mà một dân số ngừng lớn vì thế giới của nó đã đầy. Cả hai đúng về nửa của mình. Cú lên tự do là thật và nhanh, như @sec:the-132-doublings đã cho thấy. Cái trần cũng thật, và nó luôn tới. Bài học để đọc bất cứ tăng trưởng nào, của tế bào, của người, của bất cứ thứ gì nhân lên, là hỏi bạn đang nhìn nửa nào: cú lên lúc đầu, nơi nhân đôi cai trị và tương lai trông vô hạn, hay cú bẻ về sau, nơi giới hạn đã bắt đầu cắn.

::: check chk:f1-12-why-not
Hãy gọi tên ba giới hạn chặn một con vi khuẩn lớn lên tới khối lượng Trái Đất. Giới hạn nào bạn có thể đặt một con số rõ lên, và ở khoảng bao nhiêu lần nhân đôi thì một bình một lít cạn kiệt?
:::

::: check chk:f1-12-logistic
Hãy mô tả ba hồi của tăng trưởng thật trong một cái bình. Sức chứa là gì, và đường cong logistic khác đường cong mũ của câu hỏi mở đầu thế nào?
:::
