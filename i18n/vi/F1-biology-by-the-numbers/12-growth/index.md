---
title: Tăng trưởng
source: content/F1-biology-by-the-numbers/12-growth/index.md
source_hash: fad15ac4
translator: agent:f1-ch12
reviewed_by: ""
---

::: figure fig:f1-12-opening-plate {fig=f1-12-opening-plate width=1 alt="Bên trái một con vi khuẩn nhỏ xíu đơn độc, vẽ như một que ngắn với nhãn ghi một tế bào, khoảng một picôgam. Một hàng mũi tên ghi nhân đôi dẫn sang phải, mỗi bước gấp đôi bước trước, và các tế bào vẽ ra lớn dần thành một đám đông tối. Bên phải cùng là một quả cầu Trái Đất, ghi khối lượng Trái Đất, khoảng sáu nhân mười mũ hai mươi tư kilôgam. Một con số lớn giữa hai bên ghi 132 lần nhân đôi, khoảng 44 giờ. Dưới hàng có một bình chứa một lớp tế bào mỏng với một đường ghi mẻ nuôi hết thức ăn ở khoảng bốn mươi lần nhân đôi, còn xa mới tới Trái Đất. Bức tranh cho thấy nhân đôi nhanh đến mức trên giấy một con vi khuẩn đơn độc sẽ nặng hơn Trái Đất trong chưa đầy hai ngày, và rằng thức ăn, chất thải và chỗ chứa chặn nó lại từ lâu trước đó."}
Một con vi khuẩn chia đôi mỗi 20 phút làm số của nó nhân đôi ba lần một giờ. Trên giấy, 132 lần nhân đôi trong chưa đầy hai ngày sẽ tạo ra một khối tế bào nặng bằng Trái Đất. Cái bình bên dưới cho thấy vì sao điều này không bao giờ xảy ra: một mẻ nuôi thật hết thức ăn sau khoảng 40 lần nhân đôi và dừng lại. Khối lượng tế bào và khối lượng Trái Đất lấy từ [@milo2015].
:::

Năm 1798 Thomas Malthus viết một cuốn sách ngắn và cứng rắn. Ông lập luận rằng một dân số để mặc cho chính nó thì tăng theo lối nhân đôi, trong khi thức ăn để nuôi nó chỉ tăng theo lối cộng thêm, nên dân số luôn phải ép sát vào mép của thức ăn của nó và bị kéo lại bởi đói, bệnh hay chiến tranh [@malthus1798]. Lời tuyên bố ấy làm rung chuyển thế kỉ của nó và còn vang vọng trong mọi cuộc tranh luận về con người và hành tinh. Ở lõi của nó là một mẩu số học mà chương này mổ xẻ: số học của nhân đôi. Nhân đôi là loại tăng trưởng nhanh nhất mà sự sống cho thấy, và nó nhanh hơn nhiều so với cảm nhận của phần lớn người ta. Một thứ nhân đôi hết lần này đến lần khác thì không leo. Nó nổ tung.

Cách sắc nhất để cảm được điều đó là một câu hỏi nghe có vẻ phi lí. Một con vi khuẩn, loài vi khuẩn đường ruột *Escherichia coli*, có thể tách làm đôi trong khoảng 20 phút khi thức ăn dồi dào. Mỗi tế bào mới lại có thể tách tiếp. Vậy số nhân đôi mỗi 20 phút: ba lần một giờ, 72 lần một ngày. Một con vi khuẩn như thế, để mặc nó nhân đôi không bị chặn, có thể tạo ra một khối tế bào nặng bằng cả Trái Đất trong hai ngày không? Câu trả lời thật thà, tính ra trong chương này, là 132 lần nhân đôi sẽ làm được, và 132 lần nhân đôi chỉ mất khoảng 44 giờ. Trên giấy thì có. Số học nói hai ngày.

Tất nhiên điều đó không xảy ra, và nửa sau của chương nói về vì sao. Từ lâu trước lần nhân đôi thứ 132, các tế bào hết thức ăn, chìm trong chất thải của chính chúng, và hết chỗ. Một mẻ nuôi trong bình nhân đôi tự do một thời gian rồi chậm lại và dừng, sau khoảng 40 lần nhân đôi, chứ không phải 132. Đường cong của tăng trưởng thật không phải là cú vọt mất kiểm soát của câu hỏi mở đầu mà là một cú lên rồi bằng phẳng lại, đường cong logistic hình chữ S mà Pierre-Francois Verhulst đã vẽ năm 1838 [@verhulst1838]. Chương này giữ cả hai bên cạnh nhau: tốc độ kinh ngạc của nhân đôi trên giấy, và các giới hạn luôn, rốt cuộc, chặn nó lại.

Phần thưởng là một công cụ và một lời cảnh báo. Công cụ là số học của nhân đôi, thứ xuất hiện ở bất cứ đâu có cái gì tăng theo một hệ số cố định trong một khoảng thời gian cố định: tế bào trong bình, tiền theo lãi, một tin đồn, một phản ứng dây chuyền. Lời cảnh báo là không có gì nhân đôi được lâu. Hãy học cách phân biệt hai bên, cú lên tự do lúc đầu và cú ép của một giới hạn về sau, và bạn có thể đọc một đường cong tăng trưởng đúng như nó là và đoán được nơi nó phải bẻ cong.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu thời gian nhân đôi là gì, và chỉ ra rằng sau $n$ lần nhân đôi một số ban đầu được nhân lên đúng bằng $2^n$;
- đổi một thời gian nhân đôi thành số lần nhân đôi trong một khoảng thời gian cho trước, và đọc ra số đếm cuối cùng;
- tính ra rằng khoảng 132 lần nhân đôi đưa một con vi khuẩn đơn độc từ một tế bào lên khối lượng Trái Đất, và rằng đó là chưa đầy hai ngày ở thời gian nhân đôi 20 phút;
- giải thích, bằng số, vì sao tăng trưởng thật không bao giờ đạt tới một con số như thế: thức ăn, chất thải và chỗ chứa đặt ra một giới hạn, và đường cong bằng phẳng lại;
- nối thời gian nhân đôi với tốc độ tăng trưởng qua $t_d = \ln 2 / r$, và đọc cái này ra từ cái kia;
- gọi tên các ý sai thường gặp về tăng trưởng, trên hết là cảm giác rằng nhân đôi là chậm, và nói vì sao mỗi ý là sai.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, đọc lại chỗ được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:f1-12-ready
1. $2^{10}$ bằng bao nhiêu, và nó gần với lũy thừa nào của mười? (Số học phổ thông, và một con số đáng thuộc lòng.)
2. Một lượng được nhân lên với cùng một hệ số trong mỗi bước thời gian bằng nhau. Loại tăng trưởng này gọi là gì? (Phổ thông, và chương về quy tắc nhẩm.)
3. *E. coli* có thể chia trong khoảng 20 phút khi thức ăn dồi dào. Số của nó nhân đôi bao nhiêu lần trong một giờ, và trong một ngày? (Chương 9, và đếm đơn giản.)
4. Khối lượng Trái Đất là khoảng $6 \times 10^{24}$ kilôgam. Khối lượng một con vi khuẩn là khoảng $10^{-15}$ kilôgam. Trái Đất nặng hơn khoảng bao nhiêu lần? (Lũy thừa của mười.)
5. Viết lôgarit tự nhiên của 2 đến hai chữ số. (Phổ thông, hoặc một cái máy tính.)
:::

## Bản đồ của chương

Lối đi qua chương ở @fig:f1-12-chapter-map. Hai chặng đầu đặt ra câu hỏi và cố định số học của nhân đôi. Chặng thứ ba làm phép tính chủ đạo, một con vi khuẩn lên khối lượng Trái Đất. Chặng thứ tư xoay câu hỏi lại và hỏi vì sao nó không bao giờ xảy ra. Hai chặng cuối nối thời gian nhân đôi với một tốc độ tăng trưởng và làm sáng tỏ các lỗi thường gặp.

::: figure fig:f1-12-chapter-map {fig=f1-12-chapter-map width=0.9 alt="Một lối đi với sáu chặng, xếp thành hai hàng, mỗi hàng đọc từ trái sang phải, mỗi chặng có một số và một hình nhỏ. Một, câu hỏi hai ngày, một con vi khuẩn bên cạnh một quả địa cầu. Hai, nhân đôi nghĩa là gì, hai tế bào tách thành bốn. Ba, 132 lần nhân đôi, một cái thang cao của các mũi tên. Bốn, vì sao nó không bao giờ xảy ra, một cái bình với một đường mức và một dấu cảnh báo. Năm, thời gian nhân đôi và tốc độ, một cái đồng hồ với một đường cong. Sáu, các ý sai cần để ý, một tam giác cảnh báo. Ba chặng đầu dựng nên phép tính mất kiểm soát, chặng thứ tư chặn nó lại, và hai chặng cuối cho công cụ và các lời cảnh báo."}
Sáu chặng, theo thứ tự bạn gặp chúng. Bạn gặp câu hỏi ở @sec:the-two-day-question, cố định số học của nhân đôi ở @sec:what-doubling-means, làm phép tính chủ đạo ở @sec:the-132-doublings, thấy vì sao nó không bao giờ xảy ra ở @sec:why-it-never-happens, nối thời gian nhân đôi với một tốc độ tăng trưởng ở @sec:doubling-time-and-rate, và làm sáng tỏ các ý sai ở @sec:growth-wrong-ideas.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy lại. Một dự đoán sai thì có ích: bạn sẽ biết đúng lúc mình đổi ý.

1. Một con *E. coli* nhân đôi mỗi 20 phút. Để mặc nó nhân đôi tự do, bao lâu để đạt tới khối lượng Trái Đất: khoảng 2 ngày, khoảng 2 năm, hay khoảng 2000 năm? Viết dự đoán của bạn.
2. Một tế bào đơn độc được thả vào một bình thức ăn dồi dào và để qua đêm. Số của nó có cứ thế nhân đôi cho đến khi cái bình đặc kín tế bào, hay nó dừng lại từ sớm? Nếu nó dừng, cái gì chặn nó lại? Viết câu trả lời của bạn.

@sec:the-132-doublings trả lời câu hỏi thứ nhất, và @sec:why-it-never-happens trả lời câu hỏi thứ hai.
