---
title: Khoảng nghĩa là gì
source: content/F4-experiments-and-statistics/08-how-sure-are-you/04-what-the-interval-means.md
source_hash: aa7b0cb5
translator: agent:f4-ch08
reviewed_by: ""
---

Con số 95 trong một khoảng tin cậy 95 phần trăm là một lời hứa về phương pháp, không phải về một khoảng trước mặt bạn. Đây là phần mà những người cẩn thận đọc sai, nên hãy đọc hai lần. Lời hứa là thế này: nếu bạn lặp lại cả nghiên cứu nhiều lần, mỗi lần rút một mẫu mới và dựng một khoảng, thì 95 trong mỗi 100 khoảng như vậy sẽ chứa trung bình thật. Con số 95 phần trăm là tỉ lệ trúng dài hạn của công thức, gọi là độ phủ của nó.

@fig:f4-08-hundred-intervals vẽ ý tưởng. Nó cho thấy một trăm khoảng, mỗi khoảng từ mẫu riêng của nó của cùng một quần thể, xếp chồng lên trang, với trung bình thật là một đường dọc. Phần lớn các khoảng cắt qua đường, nghĩa là chúng bắt được trung bình thật. Vài cái, vẽ đậm hơn, trượt hẳn khỏi đường: mẫu của chúng tình cờ rơi cao hoặc thấp, nên khoảng chúng dựng nằm lệch về một bên. Qua một trăm, khoảng năm cái trượt, đó là ý nghĩa của độ phủ 95 phần trăm. Bạn không thể nói, từ một khoảng đơn lẻ, nó là một trong 95 cái may mắn hay một trong 5 cái lạc.

::: figure fig:f4-08-hundred-intervals {fig=f4-08-hundred-intervals width=0.85 alt="Một cột gồm nhiều khoảng ngang ngắn, cái này trên cái kia, mỗi cái là một khoảng tin cậy từ mẫu riêng của nó. Một đường dọc đơn chạy suốt cả cột, vạch trung bình thật. Phần lớn các khoảng cắt qua đường dọc và vẽ bằng màu mực thường. Vài khoảng, rải rác khắp cột, nằm hẳn về bên trái hoặc bên phải của đường và không cắt qua nó, và các cái này vẽ bằng màu nhấn và đánh một dấu chữ thập nhỏ. Một ghi chú ở chân viết khoảng năm trong một trăm trượt trung bình thật, và bạn không thể nói từ một khoảng bạn đang cầm cái kiểu nào."}
Một trăm khoảng tin cậy 95 phần trăm, mỗi cái từ mẫu riêng của nó của một quần thể. Đường dọc là trung bình thật. Khoảng chín mươi lăm khoảng cắt qua nó, và khoảng năm cái, đã đánh dấu, trượt. Con số 95 phần trăm là phần các khoảng bắt được trung bình thật qua nhiều mẫu, không phải một xác suất về một khoảng nào đó.
:::

Đây là vì sao cách đọc sai lại dễ đến thế và sai đến thế. Thật cám dỗ khi nhìn một khoảng của bạn, \qty{5.8}{cm} đến \qty{6.6}{cm}, và nói có 95 phần trăm khả năng trung bình thật nằm giữa \qty{5.8}{cm} và \qty{6.6}{cm}. Nhưng trung bình thật là một con số cố định. Nó hoặc nằm trong khoảng của bạn hoặc không, và không còn khả năng nào một khi mẫu đã rút. Con số 95 phần trăm sống ở bước trước khi bạn rút mẫu, khi công thức có 95 phần trăm khả năng cho ra một khoảng sẽ bắt được trung bình. Một khi mẫu đã trong tay, con xúc xắc đã gieo, và khoảng của bạn hoặc đã bắt được trung bình hoặc không.

::: misconception mis:f4-08-ci-probability (Một khoảng 95 phần trăm có 95 phần trăm khả năng chứa trung bình thật)
Một người đọc thấy một khoảng tin cậy 95 phần trăm \qty{5.8}{cm} đến \qty{6.6}{cm} và nghĩ nó nghĩa là 95 phần trăm khả năng trung bình thật nằm giữa \qty{5.8}{cm} và \qty{6.6}{cm}. Trung bình thật là một con số cố định, không phải một thứ có khả năng, nên cách đọc này sai. Con số 95 phần trăm là tỉ lệ trúng của phương pháp qua nhiều mẫu, không phải một xác suất về một khoảng bạn đang cầm (@sec:what-the-interval-means). Cách đọc đúng là khoảng được dựng bằng một công thức bắt được trung bình thật 95 lần trong 100.
:::

Một máy tính làm cách đọc dài hạn thành vững chắc. Rút nhiều mẫu từ một quần thể chuẩn đã biết, dựng một khoảng tin cậy 95 phần trăm từ mỗi mẫu, và đếm số lần khoảng chứa trung bình thật bạn đặt ra. Tỉ lệ ra gần 95 phần trăm, và nó làm vậy với mọi cỡ mẫu, nhỏ hay lớn, miễn là quần thể chuẩn. Hãy xem cái gì thay đổi và cái gì không: với một mẫu lớn các khoảng hẹp còn với một mẫu nhỏ chúng rộng, nhưng phần bắt được trung bình thật vẫn gần 95 phần trăm dù thế nào. Độ phủ là một tính chất của công thức, không phải của cỡ mẫu, đó là điểm mà bức tranh nêu ra và phép đếm xác nhận.

Vậy bạn được nói gì về một khoảng của bạn? Hãy nói thế này: khoảng được dựng bằng một phương pháp đúng 95 lần trong 100, và đây là dải nó cho. Một người đọc tin phương pháp thì tin khoảng theo cách họ sẽ tin một dự báo thời tiết đúng 95 ngày trong 100. Đó là một điều mạnh và hữu ích để nói. Nó không phải là một khả năng gắn với một khoảng đơn lẻ, và khác biệt đáng giữ cho thẳng, vì nó quyết định một kết quả gánh được bao nhiêu sức nặng.

::: check chk:f4-08-right-reading
Một nghiên cứu báo cáo một khối lượng quả trung bình \qty{150}{g} với một khoảng tin cậy 95 phần trăm \qty{140}{g} đến \qty{160}{g}. Một người bạn nói nó nghĩa là có 95 phần trăm khả năng trung bình thật nằm giữa \qty{140}{g} và \qty{160}{g}. Hãy nêu cái sai trong cách đọc của người bạn, và cho một cách đọc đúng.
:::
