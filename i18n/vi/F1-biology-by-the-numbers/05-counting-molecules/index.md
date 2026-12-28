---
title: Đếm phân tử
source: content/F1-biology-by-the-numbers/05-counting-molecules/index.md
source_hash: 3ed81d33
translator: agent:f1-ch05
reviewed_by: ""
---

::: figure fig:f1-05-opening-plate {fig=f1-05-opening-plate width=1 alt="Một tế bào Escherichia coli đơn lẻ được vẽ to thành một thanh que bo tròn, có nhãn ghi thể tích của nó, một femtôlít, bằng với một micrômét khối. Bên trong tế bào là một chấm nhỏ đặc, có nhãn ghi một phân tử. Dưới tế bào là một dòng số học ngắn: một nanômôlan nhân một femtôlít nhân số Avogadro là khoảng một. Tấm thẻ nói rằng một phân tử giữ ở một nanômôlan có mặt khoảng một bản trong một vi khuẩn, nên một nồng độ biến thành một số đếm phân tử qua thể tích của tế bào và số Avogadro."}
Một nanômôlan là khoảng một phân tử trong một vi khuẩn. Một nồng độ trở thành một số đếm khi bạn nhân nó với thể tích của tế bào và với số Avogadro. Ở một nanômôlan một *E. coli* giữ khoảng một bản, nên liệu một phản ứng có xảy ra hay không khi ấy là chuyện may rủi. Thể tích và cây cầu đếm phân tử đến từ [@milo2015] và [@phillips2012].
:::

Năm 2010 Yuichi Taniguchi và các cộng sự trong phòng thí nghiệm của Sunney Xie đã dựng một kính hiển vi nhạy đủ để đếm từng phân tử protein riêng lẻ bên trong từng tế bào *Escherichia coli* sống, mỗi lần một phân tử [@taniguchi2010]. Họ xem xét hơn một nghìn protein khác nhau. Nhiều protein chỉ có vài bản trong một tế bào. Hai tế bào chị em, nuôi cạnh nhau từ một tế bào mẹ, thường giữ số lượng khác nhau của cùng một protein. Một nồng độ đo được xưa nay luôn được đọc như một đại lượng trơn, như nhau trong mọi tế bào. Dưới kính hiển vi này nó vỡ ra thành những phân tử riêng rẽ mà bạn có thể đếm trên đầu ngón tay, và may rủi chia chúng không đều giữa các tế bào.

Chương này dạy kỹ năng đứng sau bức tranh đó: cách biến một nồng độ thành một số đếm phân tử, và một số đếm trở lại thành một nồng độ. Cây cầu thì ngắn. Một nồng độ là một số đếm chia cho một thể tích, nên một số đếm là một nồng độ nhân với một thể tích, một khi bạn mang cả hai qua số Avogadro. Với thể tích của một tế bào trong tay, bất kỳ nồng độ nào cũng trở thành một số đếm bản mỗi tế bào, và bất kỳ số đếm bản nào cũng trở thành một nồng độ.

Trụ neo của chương là một câu hỏi: một nanômôlan là bao nhiêu phân tử bên trong một tế bào? Một *E. coli* có thể tích gần một micrômét khối, khoảng một femtôlít. Làm phép tính, và một nanômôlan cho ra khoảng một phân tử trong tế bào đó. Vậy ở nanômôlan một vi khuẩn giữ khoảng một bản, và liệu một phản ứng có xảy ra hay không khi ấy là chuyện may rủi, chứ không phải chuyện của một nồng độ trơn. Nắm lấy kết quả đó, và bạn có thể đọc bên trong một tế bào như một tập hợp những thứ đếm được, có thứ hiện diện hàng triệu và có thứ hiện diện như một phân tử đơn độc.

## Mục tiêu

Sau chương này bạn có thể:

- biến một nồng độ thành một số đếm phân tử mỗi tế bào, dùng thể tích của tế bào và số Avogadro;
- biến một số đếm phân tử mỗi tế bào trở lại thành một nồng độ;
- nhớ thể tích của một vi khuẩn, một tế bào nấm men và một tế bào người, mỗi cái đến khoảng một hệ số hai;
- phát biểu quy tắc nanômôlan, rằng một nanômôlan là khoảng một phân tử trong thể tích của một vi khuẩn, và dùng nó để xét một số đếm;
- nói vì sao một số đếm nhỏ nghĩa là may rủi quyết định, nên một tế bào đơn lẻ có thể giữ không hoặc hai bản khi trung bình là một;
- đọc một nồng độ đo được như một trung bình trên nhiều tế bào và nhiều khoảnh khắc, chứ không như số đếm chính xác trong một tế bào.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại chỗ được nêu tên sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:f1-05-ready
1. Một [[order-of-magnitude|bậc độ lớn]] là gì, và có bao nhiêu bậc độ lớn nằm giữa \qty{1}{nM} và \qty{1}{mM}? (@sec:powers-of-ten.)
2. Vì sao thể tích của một tế bào được nêu như một khoảng kèm điều kiện, chứ không như một con số chính xác đơn lẻ? (@sec:how-big-is-a-cell và Chương 2.)
3. Một mol là gì, và một mol có khoảng bao nhiêu thứ? (Hóa học phổ thông, và @sec:honest-digits-across-scales.)
4. Một tế bào *E. coli* dài khoảng bao nhiêu và rộng khoảng bao nhiêu, và vậy thể tích của nó khoảng bao nhiêu? (Tập C1, và @sec:the-tour-of-sizes.)
5. Một nồng độ "một môlan" nghĩa là gì, theo mol cho mỗi lít? (Hóa học phổ thông.)
:::

## Bản đồ của chương

Lối đi qua chương nằm ở @fig:f1-05-chapter-map. Ba trạm đầu dựng các công cụ: cây cầu đếm phân tử, nồng độ như một số đếm chia cho một thể tích, và các thể tích tế bào cần thuộc nằm lòng. Trạm thứ tư nối chúng lại để biến một nồng độ thành một số đếm, và ngược lại. Trạm thứ năm gặp sự trung thực của con số. Hai trạm cuối đặt ý tưởng qua các thang của sự sống và dọn sạch những lỗi thường gặp.

::: figure fig:f1-05-chapter-map {fig=f1-05-chapter-map width=0.9 alt="Một con đường với bảy trạm, xếp thành hai hàng, mỗi hàng đọc từ trái sang phải, mỗi trạm có một con số và một hình nhỏ. Một, cây cầu đếm phân tử, ba bậc nối gam, mol và phân tử. Hai, nồng độ là một số đếm chia cho một thể tích, một hộp có chấm chia cho kích thước của nó. Ba, các thể tích cần biết, ba tế bào lớn dần. Bốn, từ môlan sang số bản, một trục nồng độ ánh xạ sang một số đếm. Năm, khi may rủi quyết định, các chấm rải rác với vài hộp rỗng. Sáu, qua các thang, một cái thang. Bảy, các ý tưởng sai cần coi chừng, một tam giác cảnh báo. Ba trạm đầu dựng công cụ, trạm thứ tư nối chúng, trạm thứ năm gặp sự trung thực của con số, và hai trạm cuối đặt nó và dọn sạch các lỗi."}
Bảy trạm, theo thứ tự bạn gặp chúng. Bạn dựng cây cầu đếm phân tử ở @sec:the-counting-bridge, đọc nồng độ như một số đếm chia cho một thể tích ở @sec:concentration-is-count-over-volume, và học các thể tích tế bào ở @sec:the-volumes-to-know. Bạn nối chúng ở @sec:from-molar-to-copies, gặp sự trung thực của một số đếm ở @sec:when-chance-rules, và gom tất cả ở @sec:counting-molecules-across-scales và @sec:counting-molecules-wrong-ideas.
:::

## Dự đoán

Hãy viết đáp án của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai thì hữu ích: bạn sẽ biết khoảnh khắc mình đổi ý.

1. Một protein được giữ ở \qty{1}{nM} bên trong một tế bào *E. coli*. Đó là khoảng một bản, khoảng một nghìn bản, hay khoảng một triệu bản? Hãy viết phỏng đoán và lý do của bạn.
2. Hai bài báo cẩn thận cùng đo một yếu tố phiên mã ở trung bình \qty{1}{nM} trong một *E. coli* đang sinh trưởng. Vậy mọi tế bào có bắt buộc giữ cùng số bản không? Hãy viết phỏng đoán của bạn.

@sec:from-molar-to-copies trả lời câu hỏi thứ nhất, và @sec:when-chance-rules câu thứ hai.
