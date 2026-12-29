---
title: Cái đuôi sáu histidine
source: content/F7-laboratory-methods/06-columns/05-a-tail-of-six-histidines.md
source_hash: "347c3774"
translator: agent:f7-ch06
reviewed_by: ""
---

Hãy buộc một thẻ hành lí vào chiếc va li xám, và bạn tìm ra nó trên băng chuyền của bất kì sân bay nào.

Với phần lớn protein, không ai biết một cái móc tốt. Vì thế các nhà hoá học lật ngược câu hỏi. Khi gene được thêm vài chữ cái, tế bào làm ra protein mang một cái đuôi ngắn (Chương 10, Nối DNA, kể cách làm). Cái đuôi lúc nào cũng như nhau, nên một loại hạt phục vụ được hàng nghìn protein.

::: definition def:f7-06-affinity-tag (Nhãn ái lực) {lean="none: a term of laboratory work"}
Một **nhãn ái lực** là một chuỗi ngắn hay một protein nhỏ được nối vào một protein thông qua gene của nó, để những hạt có một loại móc giữ được protein ấy. Protein và nhãn làm thành một chuỗi, gọi là một [[fusion-protein>|protein dung hợp]].
:::

Một nhãn được dùng rộng rãi có sáu gốc, tất cả đều là histidine. Vì sao là histidine, và vì sao là sáu? Câu trả lời nằm ở cái vòng cuối [[side-chain>|mạch bên]] của nó.

## Cái vòng cho đi một cặp electron

Hai trong năm góc của vòng là nguyên tử nitrogen. Một nitrogen mang một hydrogen. Nitrogen kia có hai electron không liên kết nào cần đến, một cặp tự do, và nó có thể đưa cặp này cho một ion nickel, đồng hay kẽm. Cơ thể bạn cũng dùng liên kết ấy: vòng của các histidine giữ một ion kẽm trong nhiều enzyme.

Một ion nickel có chỗ cho sáu bạn ghép như thế quanh nó. Ở loại hạt thông dụng, bốn chỗ đã bị chiếm bởi một cánh tay nắm lấy ion như các ngón của một bàn tay. Erich Hochuli và các cộng sự ở một hãng tại Basel mô tả cánh tay này năm 1987. Nó giữ kim loại chắc và để trống hai chỗ [@hochuli1987]. Hai vòng của cái đuôi vừa vào đó. @fig:f7-06-nickel cho thấy cách sắp xếp.

::: figure fig:f7-06-nickel {fig=f7-06-nickel width=1 alt="Khung a: một hạt mang một cánh tay tận cùng bằng một cái chén có bốn đầu nhọn. Cái chén giữ một ion nickel có hai điện tích dương bằng bốn đường đứt nét. Từ phía kia, hai cái vòng năm cạnh với tới nickel, mỗi vòng bằng một nitrogen. Chúng treo trên một chuỗi sáu chỗ tận cùng ở một protein màu lục, và bốn vòng nữa hướng ra ngoài. Khung b: cái vòng với hai chấm, tức cặp electron tự do, ở pH 8 thì giữ. Cũng cái vòng ấy với một proton và một dấu cộng, ở pH 5, thì buông ra."}
(a) Một ion nickel giữa cánh tay của hạt và cái đuôi của protein. Cánh tay chiếm bốn chỗ và các vòng của đuôi chiếm hai. (b) Cái vòng với cặp electron tự do, và với một proton ở chỗ của cặp ấy.
:::

Vì sao sáu, khi hai vòng đã lấp đủ chỗ? Nếu một vòng buông ra, một vòng bên cạnh thế vào. Cái đuôi cũng tìm được nhiều hơn một ion nickel trên hạt. Một ước tính đã công bố cho hằng số phân li khoảng $10^{-13}$ mol/L ở pH 8 [@bornhorst2000].

## Hai cách để buông ra

*Một proton.* Cặp electron tự do có thể nhận một proton thay cho kim loại. Khi ấy cái vòng mang điện dương và không còn gì để cho. Với một histidine điển hình trong protein, điều này xảy ra quanh pH 6,5.

*Một vòng đối thủ.* Imidazole chính là cái vòng đứng riêng, một phân tử nhỏ không có chuỗi. Ở nồng độ cao nó lấp các chỗ trên nickel, và cái đuôi không còn chỗ nào. Đây lại là đối thủ của mục trước.

::: example ex:f7-06-share-of-rings (Bao nhiêu vòng giữ được?)
Ta lấy 6,5 làm pH mà ở đó một nửa số vòng mang proton. Một vòng tự do với phần $1/(1 + 10^{6.5 - \mathrm{pH}})$.

*Ở pH 8.* Phần ấy là $1/(1 + 10^{-1.5}) = 0.969$. Cả sáu vòng cùng tự do với xác suất $0.969^6 = 0.83$.

*Ở pH 5.* Phần ấy là $1/(1 + 10^{1.5}) = 0.031$. Ngay cả hai vòng định trước cũng chỉ cùng tự do với xác suất $0.031^2 = 0.00096$, khoảng một phần nghìn.

*Điều cần nhớ.* Ba đơn vị pH biến một sự bám chặt thành không còn gì. Trong thực tế kim loại tranh chỗ với proton, nên các phần này chỉ là một phác hoạ.
:::

::: check chk:f7-06-too-much-rival
Người ta thường thêm một ít imidazole ngay trong lúc còn đang nạp protein. Vì sao bạn lại cho đối thủ vào đúng lúc ấy?
:::

## Còn ai đi cùng?

Hạt không hỏi có đuôi hay không. Nó hỏi có những vòng mang cặp electron tự do hay không. Một vài protein của mỗi tế bào có các histidine nằm cạnh nhau trên bề mặt. Chúng cũng ở lại, tuy lỏng hơn. Vi khuẩn đường ruột có ít protein như thế hơn tế bào của thú [@bornhorst2000]. Vậy một đỉnh cao hiện ra sau khi thêm đối thủ là một hỗn hợp, cho đến khi một bản gel nói khác.

Đối chứng theo đó mà ra. Hãy lấy *cùng loại tế bào nhưng không có gene mang nhãn*, cho dịch của chúng chạy qua *cùng loại hạt*, và đặt hai kết quả cạnh nhau trên một bản gel. Vạch nào có ở cả hai làn thì không đến nhờ cái đuôi.

Một ít nickel cũng có thể rời đi cùng protein. Muối nickel có hại cho người, một lí do để công việc này thuộc về phòng thí nghiệm có người giám sát.

## Cái đuôi có thể thay đổi điều gì

Sáu histidine thêm khoảng 820 g/mol. Protein huỳnh quang màu lục tăng từ 26 900 lên 27 700, tức ba phần trăm. Nó có còn là protein ấy không?

::: evidence ev:f7-06-tail-changes (Một cái đuôi histidine có làm protein thay đổi không?)
*Câu hỏi.* Cái đuôi nhỏ có làm đổi hình dạng hay độ bền của protein mang nó không?

*Phương pháp.* Mike Carson và các cộng sự so sánh các cấu trúc tinh thể đã công bố, có đuôi và không có đuôi [@carson2007]. William Booth và các cộng sự lấy mười protein có đuôi ở đầu trước, cắt đuôi đi, và đo mỗi dạng chịu được nóng đến đâu [@booth2018].

*Đối chứng.* Trong nghiên cứu thứ hai, mỗi protein được so với chính nó khi không có đuôi, trong cùng các dung dịch đệm.

*Kết quả.* Nói chung các cấu trúc giống nhau, và bản thân cái đuôi hiếm khi được thấy trong đó. Trong mười protein, bốn protein chịu nóng tốt hơn khi không có đuôi, hai protein tốt hơn khi có đuôi, và bốn protein không khác nhau rõ rệt. Các khác biệt là vài độ.

*Loại trừ.* Câu "cái đuôi không thay đổi gì".

*Còn bỏ ngỏ.* Mười protein là ít, và một cái đuôi gần hốc có thể gây hại nhiều hơn.
:::

Có một cách gỡ mối nghi này. Giữa đuôi và protein có thể đặt một đoạn ngắn mà một enzyme nhất định cắt được. Sau cột thứ nhất, enzyme cắt đuôi đi, và hỗn hợp lại chạy qua cùng loại hạt. Lần này cái đuôi và các protein của tế bào chủ ở lại, còn protein cần tìm chảy *thẳng qua*. Một protein được giữ một lần rồi sau đó không được giữ nữa đã qua hai phép thử.

Người đọc hỏi bốn điều. Cái đuôi ở đầu nào? Nó đã được cắt đi trước khi đo chưa? Có làn nào dành cho tế bào thiếu gene mang nhãn không? Và protein có đuôi còn làm được việc của nó trong tế bào không? Chương 12, Can thiệp vào gene, trở lại với câu hỏi cuối.
