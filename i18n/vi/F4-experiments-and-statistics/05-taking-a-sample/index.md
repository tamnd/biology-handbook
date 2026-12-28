---
title: Lấy mẫu
source: content/F4-experiments-and-statistics/05-taking-a-sample/index.md
source_hash: 03e8b96c
translator: agent:f4-ch05
reviewed_by: ""
---

::: figure fig:f4-05-opening-plate {fig=f4-05-opening-plate width=1 alt="Hai nửa cạnh nhau, mỗi nửa cho thấy cùng một khu vườn với một máng ăn cho chim, một hàng rào cây ở bên phải và một người cầm sổ tay. Nửa bên trái mang tiêu đề phép đếm dễ, những con chim dễ thấy. Tám con chim ồn ăn giữa chỗ trống quanh máng ăn, và cuốn sổ ghi tám. Ba con chim nhỏ nhát đậu trong hàng rào, vẽ mờ, và một ghi chú ghi tám con chim ồn được đếm, ba con chim nhát bị bỏ sót. Nửa bên phải mang tiêu đề phép đếm công bằng, các ô vuông rút ngẫu nhiên. Khu vườn được chia thành một lưới mười hai ô vuông bằng nhau, và bốn ô được tô bóng. Các ô được tô giữ ba con chim ồn và một con chim nhát của hàng rào, và một ô được tô thì trống. Cuốn sổ ghi mười hai, và một ghi chú ghi bốn con chim trong bốn của mười hai ô, nên khoảng mười hai con trong vườn. Một cặp xúc xắc bên lưới đại diện cho việc rút ngẫu nhiên các ô."}
Hai cách đếm số chim trong một khu vườn. Bên trái phép đếm lấy những con chim dễ thấy, đàn chim ồn ào ở máng ăn, và bỏ sót những con chim nhát trong hàng rào, nên nó ra quá thấp. Bên phải khu vườn được chia thành các ô vuông bằng nhau, một vài ô được rút bằng các số ngẫu nhiên, và mọi con chim trong mỗi ô được rút đều được đếm, ồn hay nhát. Chương này nói về khác biệt giữa hai phép đếm.
:::

Bạn muốn biết có bao nhiêu con chim sống trong một khu vườn, hay những cây sồi của một khu rừng cao bao nhiêu, hay bao nhiêu phần ếch trong một cái ao mang một căn bệnh. Bạn không thể nhìn mọi con chim, mọi cây, mọi con ếch. Chúng quá nhiều, chúng di chuyển, và một số ẩn mình. Nên bạn nhìn một vài con và để vài con ấy nói thay cho nhiều con. Vài con bạn nhìn là một mẫu, và nhiều con bạn muốn biết là một quần thể. Cả chương này nói về một câu hỏi: khi nào một mẫu nói đúng thay cho quần thể của nó, và khi nào nó nói dối?

Một mẫu nói dối khi cách bạn thu nó lặng lẽ thiên về một số thành viên của quần thể hơn số khác. Hãy đứng ở một máng ăn cho chim và đếm, bạn đếm những con chim dạn đến máng ăn và bỏ sót những con nhát trong hàng rào. Hãy xin người tình nguyện và bạn nghe từ những người thích trả lời. Hãy đi dọc mép một cánh đồng và bạn đo những cây bên lối đi, không phải những cây sâu trong vụ mùa. Trong mỗi trường hợp mẫu không phải một bản sao nhỏ của quần thể. Nó là một bản sao nhỏ của một góc của quần thể, và con số bạn đọc từ nó là sai, dù bạn đếm cẩn thận đến đâu.

Cách chữa là lấy bàn tay của chính bạn ra khỏi việc chọn và trao nó cho ngẫu nhiên. Nếu mọi thành viên của quần thể có một cơ hội đã biết để rơi vào mẫu, và một mình ngẫu nhiên quyết định con nào rơi vào, thì không góc nào được thiên vị, và mẫu là một bản sao nhỏ công bằng của toàn thể. Một phép đếm từ một mẫu như vậy vẫn có thể trật con số thật một chút, vì ngẫu nhiên chia cho bạn một lượt rút hơi cao hay hơi thấp, nhưng nó không nghiêng về một phía một cách có chủ ý. Cái nghiêng đến từ cách bạn chọn được gọi là thiên lệch lấy mẫu, và nó là cái lỗi lặng lẽ mà chương này dạy bạn thấy và cắt bỏ.

Điều này quan trọng cho mọi chương theo sau. Các phép kiểm định và khoảng của Phần III đều dựa trên cùng một giả định, rằng dữ liệu trong tay là một lượt rút công bằng từ quần thể bạn muốn nói về. Một phép kiểm định không thể biết bạn đã thu dữ liệu thế nào. Cho nó một mẫu lệch và nó cho bạn một câu trả lời tự tin, gọn gàng, sai. Nên sự cẩn thận bạn dành lúc đầu, trong việc chọn, định giá trị cho mọi thứ bạn tính ở cuối [@whitlock2020].

## Mục tiêu

Sau chương này bạn có thể:

- nói một quần thể và một mẫu là gì, và gọi tên quần thể mà một nghiên cứu cho trước muốn nói về;
- nói điều gì làm một mẫu thành một lượt rút công bằng: mọi thành viên có một cơ hội đã biết để được chọn, và một mình ngẫu nhiên chọn;
- nhận ra thiên lệch lấy mẫu, nơi cách bạn thu mẫu thiên về một số thành viên hơn số khác, và gọi tên các dạng thường gặp của nó;
- giải thích vì sao một mẫu lệch lớn hơn không tốt hơn một mẫu nhỏ, và có thể tệ hơn;
- rút các chỗ và các thời điểm một cách ngẫu nhiên, bằng các số ngẫu nhiên, để mẫu không nghiêng theo các lựa chọn của bạn.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời chưa đến, hãy đọc lại chỗ được nêu tên sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:f4-05-ready
1. Chọn một thứ gì đó một cách ngẫu nhiên nghĩa là gì? (Tập F4, Chương 3.)
2. Một cái túi chứa 100 viên bi, 60 đỏ và 40 xanh. Bạn rút 10 viên mà không nhìn. Bạn trông đợi khoảng bao nhiêu viên đỏ, và bạn có ngạc nhiên vì 7 viên đỏ không? (Toán phổ thông.)
3. Vì sao bạn đo nhiều hơn một cây con trong một nhóm, thay vì một cây? (Tập F4, Chương 4.)
4. Một phân số là gì, viết như một phần của một toàn thể, ví dụ 3 con chim trong 20 con? (Toán phổ thông.)
5. Một cuộc khảo sát một thị trấn chỉ hỏi những người trong một con phố. Nêu một cách mà những người ấy có thể khác với phần còn lại của thị trấn. (Khoa học phổ thông.)
:::

## Bản đồ của chương

Đường đi qua chương nằm trong @fig:f4-05-chapter-map. Điểm dừng đầu nói một mẫu dùng để làm gì. Điểm thứ hai dựng lượt rút công bằng. Điểm thứ ba cho thấy một lượt rút đi sai thế nào, điểm thứ tư cho thấy vì sao một lượt rút sai lớn hơn không chữa được nó, và điểm cuối đưa lượt rút công bằng vào việc ngoài đồng.

::: figure fig:f4-05-chapter-map {fig=f4-05-chapter-map width=0.9 alt="Một con đường với năm điểm dừng, từ trái sang phải, mỗi điểm có một con số và một biểu tượng nhỏ. Một, một mẫu đại diện cho gì, một vòng tròn nhỏ bên trong một vòng tròn lớn. Hai, mỗi thành viên một cơ hội đã biết, một con xúc xắc trên một danh sách tên. Ba, một mẫu đi sai thế nào, một cái xẻng chỉ lấy những cây gần trong một cánh đồng. Bốn, một mẫu lệch lớn hơn, hai cái bia đều lệch tâm, một cái có các lỗ rải lỏng và một cái có các lỗ chụm chặt. Năm, rút các chỗ một cách ngẫu nhiên, một lưới ô vuông với một vài ô được tô. Điểm đầu nói một mẫu dùng để làm gì, ba điểm kế dựng và canh giữ lượt rút công bằng, và điểm cuối đưa nó vào việc."}
Năm điểm dừng, theo thứ tự bạn gặp chúng. Bạn học một mẫu đại diện cho gì ở @sec:what-a-sample-stands-for, dựng lượt rút công bằng ở @sec:every-member-a-known-chance, thấy lượt rút đi sai ở @sec:how-a-sample-goes-wrong, học vì sao cỡ không chữa được nó ở @sec:a-bigger-biased-sample, và rút các chỗ một cách ngẫu nhiên ở @sec:drawing-places-at-random.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ lại tờ giấy. Một phỏng đoán sai cũng có ích: bạn sẽ biết đúng lúc mình đổi ý.

1. Một chương trình phát thanh xin thính giả gọi vào và nói họ có hài lòng với lịch xe buýt mới không. Chín trong mười người gọi nói họ ghét nó. Điều này có cho thấy phần đông người trong thị trấn ghét lịch này không? Hãy viết có hoặc không, và một lí do.
2. Một nhà sinh học muốn biết chiều cao trung bình của cỏ trên một bãi cỏ. Cô đi ngang bãi cỏ và ngắt mười lá cỏ cao nhất cô tìm được, rồi lấy trung bình của chúng. Đây có phải một ước lượng công bằng về chiều cao trung bình của bãi cỏ không? Hãy viết có hoặc không, và nói nó nghiêng về phía nào.

@sec:how-a-sample-goes-wrong trả lời câu hỏi thứ nhất, và @sec:every-member-a-known-chance trả lời câu hỏi thứ hai.
