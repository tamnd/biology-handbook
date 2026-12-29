---
title: Đếm bằng trình tự
source: content/B1-microbiology/07-counting-microbes/06-counting-by-sequence.md
source_hash: "8805e9e5"
translator: agent:b1-ch07
reviewed_by: ""
---

Một ống nhỏ trên bàn thí nghiệm chứa một giọt trong suốt. Đó là những gì còn lại của một màng lọc mang các tế bào của một cái hồ: màng lọc được lắc với các hạt nhỏ cho đến khi các tế bào vỡ ra, rồi mọi thứ trừ [[dna>|DNA]] được rửa đi. Trong giọt ấy không còn tế bào nào. Vậy mà sẽ có người đọc ra từ nó những vi khuẩn nào đã sống trong hồ, và bao nhiêu.

Mẹo này dựa vào một gene. Mọi tế bào đều xây protein bằng [[ribosome]], và một phần của nó, RNA ribosome 16S, được làm theo một gene mà vi khuẩn nào cũng có (Tập G2 kể thêm). Vài đoạn của gene này gần như giống nhau ở mọi vi khuẩn, còn những đoạn khác thì khác nhau giữa các loại. Các đoạn giống nhau làm tay cầm để sao chép gene ấy ra khỏi bất kì DNA nào. Các đoạn kia làm bảng tên.

## Hai con số từ một giọt

Có hai cách dùng gene ấy, và chúng trả lời những câu hỏi khác nhau.

*Đọc các bảng tên.* Sao chép gene từ giọt nước, đọc vài chục nghìn bản sao, và xếp chúng theo loại. Cách này cho các tỉ lệ: 30 phần trăm số đoạn đọc thuộc loại này, và 2 phần trăm thuộc loại kia. Chương 10, "Ba lãnh giới của sự sống", kể cách này đã tìm ra những gì.

*Đếm các gene.* Chia giọt nước thành rất nhiều giọt li ti, và cho gene được sao chép trong mỗi giọt ([[polymerase-chain-reaction>|PCR]], trong Tập F7). Giọt nào nhận ít nhất một gene thì sáng lên. Giọt không có gene nào thì vẫn tối. Cái đĩa trống của phần 3 bây giờ trở lại.

::: example ex:b1-07-dark-droplets (Đếm bằng những giọt tối)
Một cái máy làm ra 20 000 giọt, mỗi giọt một nanolit [@hindson2011]. Chất lỏng là DNA từ ao của ta, pha loãng mười lần. Sau đó 15 580 giọt vẫn tối. Con số này là số đặt ra.

*Phần các giọt tối* là $15\,580/20\,000 = 0.779$.

*Trung bình.* Một phần $e^{-m}$ các giọt tối khi trung bình có $m$ gene trong một giọt. Vậy trung bình là $-\ln 0.779 = 0.25$.

*Trở về cái cốc.* Đó là 0,25 gene trong một nanolit, tức 250 000 trong một mililit của chất lỏng đã pha loãng. Gấp mười lần lên thành 2 500 000 bản sao trong mỗi mililit của cốc.
:::

Vậy câu trả lời thứ năm là 2 500 000. Nó lớn hơn gấp đôi số tế bào mà ta thấy trên lưới. Làm sao có thể có nhiều gene hơn tế bào?

## Một tế bào, nhiều bản sao

Một vi khuẩn có thể mang gene 16S hơn một lần. *E. coli* có bảy bản sao trong hệ gene của nó [@asai1999]. Trong các hệ gene mà Steven Stoddard và cộng sự đã thu thập, vi khuẩn có từ 1 đến 15 bản [@stoddard2015]. Vậy số đếm gene không phải là số đếm tế bào, và tỉ lệ của các đoạn đọc không phải là tỉ lệ của các tế bào.

::: example ex:b1-07-four-kinds (Bốn loại bằng nhau mà trông không bằng nhau)
Một hỗn hợp đặt ra có bốn loại vi khuẩn, mỗi loại 100 tế bào (@fig:b1-07-sequence-count). Chúng mang 1, 2, 4 và 7 bản sao của gene.

*Số bản sao.* 100, 200, 400 và 700, gộp lại là 1 400.

*Tỉ lệ của các đoạn đọc.* 7, 14, 29 và 50 phần trăm.

*Đường về.* Chia mỗi tỉ lệ cho số bản sao, và cả bốn lại bằng nhau. Cách ấy làm được với những loại đã biết hệ gene. Với một loại chưa ai nuôi được, con số ấy là một ước đoán từ họ hàng của nó.
:::

::: figure fig:b1-07-sequence-count {fig=b1-07-sequence-count width=1 alt="Hình vẽ gồm ba cột. Cột trái, các tế bào: bốn que với bốn sắc độ, ghi loại 1 đến loại 4, bên trong có 1, 2, 4 và 7 vạch nhỏ chỉ các bản sao của gene. Cột giữa, một cột chồng cho các tế bào: bốn phần bằng nhau, mỗi phần 25 phần trăm. Cột phải, một cột chồng cho các đoạn đọc: 7, 14, 29 và 50 phần trăm. Các đường nối ranh giới của các phần trong hai cột chồng."}
Số tế bào bằng nhau và số đoạn đọc không bằng nhau. Các vạch trong tế bào là các bản sao của gene 16S. Hỗn hợp là số đặt ra. Số bản sao nằm trong khoảng của các vi khuẩn thật.
:::

## Sai số đi vào từ đâu

Số bản sao là một sai số. Các sai số khác lớn đến đâu? Bạn chỉ có thể tìm ra khi biết trước sự thật. Vì vậy người ta trộn những vi khuẩn đã biết với lượng đã biết, cho hỗn hợp đi qua mọi bước, rồi so sánh.

::: evidence ev:b1-07-known-mixtures (Bước nào làm lệch các tỉ lệ nhiều nhất?)
*Câu hỏi.* Một mẫu đi qua việc phá vỡ tế bào, sao chép gene, rồi đọc. Bước nào làm các tỉ lệ thay đổi nhiều nhất?

*Phương pháp.* Những hỗn hợp đã biết gồm đến bảy loại vi khuẩn được làm theo ba cách: từ tế bào nguyên vẹn, từ DNA đã tinh sạch, và từ các bản sao của gene. Michael McLaren, Amy Willis và Benjamin Callahan tính xem với mỗi cặp loại, tỉ số giữa chúng lệch đi bao nhiêu [@mclaren2019].

*Đối chứng.* Các hỗn hợp làm từ bản sao chỉ đi qua bước đọc. Các hỗn hợp làm từ DNA đi qua bước sao chép và bước đọc. Vậy sự khác nhau giữa hai bộ thuộc về một bước.

*Kết quả.* Với tế bào nguyên vẹn, một tỉ số lệch trung bình 5,6 lần, và 29 lần ở cặp tệ nhất. Với DNA tinh sạch, nó là 2,7, và với bản sao là 1,2.

*Loại trừ.* Rằng cái máy đọc là rắc rối chính. Phần lớn sai số nảy sinh trước nó, nhất là ở nơi tế bào bị phá vỡ. Vài tế bào có thành cứng và giữ lại DNA của mình.

*Còn bỏ ngỏ.* Sai số gần như giống nhau trong mỗi hỗn hợp, nên người ta có thể sửa nó. Với một cái hồ có hàng nghìn loại chưa biết, không ai trộn trước được sự thật.
:::

Ba sai số nữa không có gì tương tự trên đĩa.

*Khách lạ.* DNA ở khắp nơi, trong nước của phòng thí nghiệm và cả trong các bộ hoá chất. Susannah Salter và cộng sự pha loãng một chủng thuần khiết của một vi khuẩn đã biết theo từng bước mười lần, từ khoảng một trăm triệu tế bào xuống một nghìn, và cho giải trình tự ở ba viện. Trong các mẫu đặc, họ thấy vi khuẩn mà họ đã cho vào. Trong các mẫu loãng nhất, phần lớn đoạn đọc thuộc về những khách lạ từ các bộ hoá chất [@salter2014]. Vì vậy một mẫu ít tế bào cần có một mẫu trống bên cạnh, cùng đi qua mọi bước.

*Bóng ma.* DNA có thể tồn tại lâu hơn tế bào của nó. Paul Carini và cộng sự xử lí đất sao cho chỉ còn DNA bên trong tế bào nguyên vẹn là đọc được. Trung bình 40 phần trăm DNA của vi khuẩn và nấm trong đất không nằm trong tế bào nguyên vẹn [@carini2016].

*Tỉ lệ che giấu lượng.* Các đoạn đọc cho biết một loại chiếm phần nào của tổng thể, và không nói gì về độ lớn của tổng thể.

::: example ex:b1-07-share-and-amount (Loại nào đã tăng?)
Số đặt ra. Mùa xuân, một cái ao có 800 000 tế bào loại A và 200 000 tế bào loại B trong một mililit. Mùa hè nó có 80 000 tế bào A, và vẫn 200 000 tế bào B.

*Các đoạn đọc nói gì* (mỗi tế bào một bản sao). Mùa xuân A chiếm 80 phần trăm và B 20. Mùa hè A chiếm $80/280 = 29$ phần trăm và B 71.

*Sự thật.* B không thay đổi chút nào. A đã co lại còn một phần mười. Muốn thấy điều đó, bạn cần thêm một con số, số tế bào trong một mililit, và bạn đã học cách tìm nó.
:::

Doris Vandeputte và cộng sự làm việc này với mẫu phân của những người khoẻ mạnh. Số tế bào vi sinh vật trong một gam khác nhau đến mười lần giữa người này và người khác [@vandeputte2017].

## Năm câu trả lời, một cái cốc

Bây giờ hãy đặt năm câu trả lời cạnh nhau.

::: compare cmp:b1-07-five-answers (Một cốc nước ao, đếm theo năm cách, với số đặt ra)
| | Trong một mililit | Cái gì được đếm | Nó không thấy gì |
| --- | --- | --- | --- |
| Lưới | 1 200 000 | mọi thứ trông giống tế bào | nó có sống không; tế bào lẩn trong màng lọc |
| Hai thuốc nhuộm | 780 000 | tế bào có màng nguyên vẹn | chúng có phân chia được không |
| Đĩa | 4 000 | bất cứ thứ gì bắt đầu một khuẩn lạc trên thức ăn này trong thời gian này | tế bào chết, đang nghỉ, chậm và đói; cỡ của các cụm |
| Ánh sáng | ít hơn 10 000 000 | bao nhiêu ánh sáng bị hắt sang bên | những số nhỏ; các hạt là gì |
| Bản sao của gene | 2 500 000 | các bản sao của một gene | chúng đến từ bao nhiêu tế bào; các tế bào ấy có sống không |
:::

Không dòng nào của bảng sai. Hãy thử đi từ dòng này sang dòng kia. Lấy 1 200 000 tế bào và bỏ đi những tế bào có màng rách: 780 000. Bỏ đi những tế bào đang nghỉ, những tế bào chậm, những tế bào ghét món ăn, hoặc những tế bào rơi xuống trong một cụm: 4 000. Trở lại với mọi tế bào, và cho mỗi tế bào khoảng hai bản sao của gene: 2 500 000.

Vậy trong hai con số của Razumov, số nào là số vi khuẩn trong ao? Nếu bạn hỏi có bao nhiêu chất sống lơ lửng trong nước, hãy lấy con số một triệu. Nếu bạn hỏi có bao nhiêu tế bào thuộc loại ưa món ăn này và mọc được trong hai ngày, hãy lấy con số ba nghìn. "Số vi khuẩn" là một nửa câu. Nửa kia là cách đếm.

::: check chk:b1-07-five-again
Con số nào trong năm con số sẽ thay đổi nếu có người đun sôi cái cốc rồi để nguội trước khi đếm? Với mỗi số, hãy nói nó giảm, giữ nguyên hay có thể đi theo cả hai hướng.
:::

Một cái cốc đã đủ để đi lạc. Những con số này trông ra sao, từ một cốc nước uống đến một thìa sữa chua?
