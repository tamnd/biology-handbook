---
title: Tương quan không phải nhân quả
source: content/F4-experiments-and-statistics/14-lines/04-correlation-is-not-causation.md
source_hash: 0ef926fd
translator: agent:f4-ch14
reviewed_by: ""
---

Một tương quan cao kéo mạnh tâm trí. Khi hai phép đo cùng tăng chặt như tiếng dế gáy và nhiệt độ, người ta cảm thấy cái này hẳn phải gây ra cái kia. Đôi khi đúng vậy. Nhưng hệ số tương quan và đường hồi quy chỉ đo rằng hai thứ đi cùng nhau. Không cái nào nói được vì sao, và đọc một nguyên nhân vào một đường thẳng là một trong những lỗi thường gặp nhất của cả môn học.

Hãy nhìn nó qua một trường hợp giản dị. Đo chiều dài bàn chân và điểm đọc của mỗi đứa trẻ trong một trường, từ đứa nhỏ nhất sáu tuổi đến đứa lớn nhất mười bốn tuổi. Hai thứ cùng tăng, và tương quan cao: trẻ có bàn chân dài hơn đọc tốt hơn. Không ai tin rằng một bàn chân dài hơn làm một đứa trẻ biết đọc, hay việc đọc làm bàn chân dài ra. Một thứ thứ ba, tuổi của đứa trẻ, chi phối cả hai: trẻ lớn hơn có cả bàn chân dài hơn lẫn nhiều năm đi học hơn. Mối liên hệ giữa chiều dài bàn chân và việc đọc là có thật trong dữ liệu, và nó cũng rỗng, vì thứ làm cả hai thay đổi không phải là cái nào trong hai thứ bạn đã vẽ.

::: definition def:f4-14-lurking (Biến ẩn)
Một **biến ẩn** là một thứ thứ ba, thường không được đo, chi phối hai thứ khác và do đó làm chúng cùng tăng hay cùng giảm mà không cái nào gây ra cái nào. Khi có một biến ẩn đang tác động, tương quan giữa hai thứ được đo là có thật nhưng không cho bạn biết gì về một nguyên nhân, vì lực đứng sau mối liên hệ là thứ thứ ba, không phải cái nào trong hai thứ đó.
:::

Một tương quan giữa hai phép đo có thể đến theo hơn một cách, và chỉ một trong các cách đó là nguyên nhân mà bạn bị cám dỗ để đọc ra. Phép đo thứ nhất có thể chi phối phép đo thứ hai. Phép đo thứ hai có thể chi phối phép đo thứ nhất. Một biến ẩn có thể chi phối cả hai, như tuổi chi phối bàn chân và việc đọc. Hoặc mối liên hệ có thể là sự may rủi của một mẫu nhỏ, một đám điểm tình cờ bị nghiêng. Biểu đồ phân tán và tương quan không phân biệt được các cách này, vì chúng trông giống nhau trong dữ liệu. @fig:f4-14-lurking vẽ đám điểm bàn chân và việc đọc hai lần: một lần là một đám đi lên duy nhất, và một lần với bọn trẻ được tách theo tuổi thành các chùm riêng, nơi trong mỗi tuổi mối liên hệ biến mất. Sự tách cho thấy tuổi đang làm công việc đó.

::: figure fig:f4-14-lurking {fig=f4-14-lurking width=1 alt="Hai ô, mỗi ô vẽ điểm đọc theo cạnh bên và chiều dài bàn chân dọc theo đáy cho cùng mười hai học sinh được đặt ra. Ô bên trái, một đám, cho thấy các điểm đi lên từ góc dưới bên trái đến góc trên bên phải: bàn chân dài hơn đi với điểm đọc cao hơn. Ô bên phải, tách theo tuổi, cho thấy cùng các điểm đó thành ba chùm riêng, một chùm nhỏ tuổi ở góc dưới bên trái, một chùm ở giữa, và một chùm lớn tuổi hơn ở góc trên bên phải. Các chùm được ghi nhỏ tuổi nhất, tuổi giữa và lớn tuổi nhất. Qua mỗi chùm có một đoạn ngang ngắn: trong một tuổi, điểm đọc không thay đổi theo chiều dài bàn chân. Sự đi lên chỉ có giữa các chùm, và tuổi tạo ra nó."}
Cùng mười hai đứa trẻ được đặt ra, vẽ hai lần. Bên trái đám điểm đi lên và tương quan là 0,97. Bên phải bọn trẻ được tách theo tuổi, và trong mỗi tuổi đường thẳng nằm ngang và tương quan bằng không.
:::

::: pitfall pit:f4-14-cause
Đừng viết rằng phép đo này gây ra phép đo kia vì chúng tương quan, dù đường thẳng khít đến đâu. Hãy viết rằng chúng đi cùng nhau. Một khẳng định về nguyên nhân cần nhiều hơn một tương quan: hoặc một thí nghiệm thay đổi một thứ và giữ phần còn lại cố định, như các Chương 1 đến 3 của tập này đã trình bày, hoặc một lập luận chặt đến mức mọi biến ẩn đã bị loại trừ.
:::

Vậy cần gì để xứng với từ nguyên nhân? Các chương đầu của tập này đã cho câu trả lời: thay đổi một thứ có chủ đích, phân các đơn vị vào các nhóm bằng ngẫu nhiên, và giữ phần còn lại cố định, để chỉ có may rủi, không bao giờ là một thói quen của các đơn vị, có thể xếp một biến ẩn thẳng hàng với cách xử lí. Một tương quan tìm thấy trong dữ liệu mà ai đó thu thập, không thay đổi gì có chủ đích, không làm được điều này, vì bao nhiêu biến ẩn cũng có thể đứng sau mối liên hệ. Đó là lí do một đường khít từ một cuộc khảo sát là lí do để chạy một thí nghiệm, không phải một kết quả để báo cáo như một nguyên nhân.

::: check chk:f4-14-lurking
Qua một tập các thị trấn, số cò làm tổ và số trẻ sinh ra trong một năm có tương quan dương. Hãy nêu tên một biến ẩn có thể chi phối cả hai, và nói vì sao tương quan đó không phải bằng chứng rằng cò mang trẻ đến.
:::

Không điều nào ở đây làm một tương quan trở nên vô giá trị. Một mối liên hệ chặt chỉ vào một thứ đáng theo đuổi, và nó có thể dự đoán tốt ngay cả khi nó không giải thích: nhịp gáy dự đoán nhiệt độ dù hơi ấm có là nguyên nhân hay không. Quy tắc là giữ hai công việc tách nhau. Dùng một tương quan để dự đoán và để tìm manh mối. Dùng một thí nghiệm để khẳng định một nguyên nhân. Đường thẳng trên biểu đồ phân tán làm công việc thứ nhất và không bao giờ làm công việc thứ hai.
