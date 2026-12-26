---
title: Đọc giá trị p
source: content/F4-experiments-and-statistics/09-the-shuffle/04-read-the-p-value.md
source_hash: 36930f04
translator: agent:f4-ch09
reviewed_by: ""
---

Phân bố không cho bạn biết các khoảng cách mà riêng ngẫu nhiên tạo ra. Kết quả của bạn là một khoảng cách 9 milimét. Câu hỏi mà phép kiểm định đặt ra để trả lời giờ là một việc đếm: bao nhiêu trong hai mươi lần chia cho một khoảng cách rộng bằng 9 milimét, hoặc rộng hơn? Phần của các lần chia vươn xa đến thế là giá trị p, con số duy nhất mà phép kiểm định trả về. Nó là khả năng, giả như phân bón đang chẳng làm gì, của một lần chia cực đoan bằng lần bạn đã thấy. Một phần nhỏ nói kết quả của bạn khó đạt được do cái may của lần chia; một phần lớn nói nó là loại khoảng cách mà lần chia thường tạo ra.

Hãy đếm từ phân bố không. Đọc bảng đếm, một lần chia cho hiệu cộng 9 và không lần chia nào cho hơn, vì cộng 9 là khoảng cách rộng nhất bất kì lần chia nào có thể tạo. Vậy một lần chia trong hai mươi vươn xa bằng kết quả của bạn theo hướng xử lí dẫn trước. Phần đó là một trong hai mươi, bằng 0.05. Đây là giá trị p khi bạn chỉ đếm các lần chia nghiêng về nhóm xử lí, các lần chia có hiệu cộng 9 trở lên. Một phép đếm chỉ nhìn một hướng là một giá trị p một phía, và @fig:f4-09-p-value-tail tô cột duy nhất mà nó đếm.

::: figure fig:f4-09-p-value-tail {fig=f4-09-p-value-tail width=1 alt="Hai bản của cùng biểu đồ cột phân bố không, cạnh nhau, mỗi bản có các cột tại trừ chín tới cộng chín milimét với chiều cao một, một, hai, ba, ba, ba, ba, hai, một, một. Bản bên trái, mang tiêu đề một phía, chỉ tô cột xa bên phải tại cộng chín và mang nhãn một lần chia trong hai mươi, p bằng 0.05. Bản bên phải, mang tiêu đề hai phía, tô cả hai cột ở đầu, tại cộng chín và trừ chín, và mang nhãn hai lần chia trong hai mươi, p bằng 0.10. Mũi tên đánh dấu kết quả quan sát được nằm trên cột cộng chín ở cả hai bản."}
Giá trị p là phần được tô của các lần chia. Chỉ đếm các lần chia nghiêng về nhóm xử lí, giá trị p một phía là một lần chia trong hai mươi, 0.05. Đếm các lần chia rộng bằng theo hướng nào cũng được, giá trị p hai phía là hai lần chia trong hai mươi, 0.10.
:::

Đếm một hướng hay cả hai là một lựa chọn bạn phải làm trước khi nhìn, và nó tùy vào câu hỏi bạn đã hỏi. Nếu bạn đặt ra kiểm định liệu phân bón có làm rễ dài hơn, thì một nhóm đối chứng đánh bại nhóm xử lí sẽ không chống đỡ cho lời khẳng định của bạn, nên bạn chỉ đếm đuôi xử lí dẫn trước: một giá trị p một phía 0.05. Nếu bạn đặt ra kiểm định liệu phân bón có làm rễ đổi chút nào không, theo hướng nào cũng được, thì một khoảng cách 9 milimét theo hướng kia sẽ cũng đáng kể, nên bạn đếm cả hai đuôi. Phân bố không cho một lần chia tại cộng 9 và một tại trừ 9, hai lần chia trong hai mươi, một giá trị p hai phía 0.10.

::: check chk:f4-09-count-tail
Giả sử kết quả của bạn đã là một hiệu cộng 7 milimét thay vì cộng 9. Dùng bảng đếm ở @sec:build-the-null-by-shuffling, đếm các lần chia có hiệu cộng 7 trở lên và cho giá trị p một phía. Rồi đếm các lần chia có hiệu 7 trở lên theo hướng nào cũng được và cho giá trị p hai phía.
:::

Đếm hai phía là mặc định an toàn hơn, vì nó không dựa vào một hướng mà bạn có thể đã tự thuyết phục mình sau khi thấy dữ liệu. Hãy quyết định phía từ câu hỏi, viết nó xuống trước khi kiểm định, và báo cáo phía bạn đã dùng, để người đọc có thể phán xét con số. Báo cáo một giá trị p một phía mà không cố định hướng trước là một cách khiến một kết quả trông mạnh gấp đôi so với thực chất, và người đọc không thể bắt được điều đó từ riêng con số.

Một nét của thí nghiệm nhỏ này đáng giữ lại. Giá trị p nhỏ nhất mà ba rễ chọi ba rễ có thể cho là một trong hai mươi, 0.05, vì khoảng cách rộng nhất có thể đạt được bởi đúng một lần chia. Không lần chia ba chọi ba nào có thể trao cho bạn một giá trị p một phía dưới 0.05, dù các rễ có sắp gọn tới đâu. Một mẫu nhỏ thế này tự nó không thể tạo bằng chứng mạnh, dù kết quả rơi thế nào, và phép thử hoán vị cho bạn thấy giới hạn đó rõ ràng: nó là cỡ của cái đuôi nhỏ nhất mà các lần chia cho phép. Để có một giá trị p nhỏ hơn bạn cần nhiều đơn vị hơn, cho nhiều lần chia hơn và vì thế một cái đuôi mịn hơn. @sec:how-many-shuffles bàn tới chuyện xảy ra khi các lần chia nhiều quá mức bạn có thể liệt kê.

::: example ex:f4-09-read-the-answer (Đọc kết quả bằng lời mộc mạc)
Thí nghiệm cho một hiệu 9 milimét, xử lí dẫn trước. Giá trị p hoán vị một phía là 0.05: nếu phân bón chẳng làm gì, một lần chia trong hai mươi sẽ trao cho bạn một khoảng cách rộng thế này do riêng ngẫu nhiên. Đó là bằng chứng yếu, ở ngay sàn của những gì ba chọi ba có thể cho. Bạn sẽ không khẳng định phân bón có tác dụng dựa trên kết quả này; bạn sẽ nói nó chỉ về hướng đó và chạy một thử nghiệm lớn hơn. Phép kiểm định đã làm xong việc của nó, không phải để tuyên bố người thắng mà để đặt một con số trung thực lên việc ngẫu nhiên có thể dễ dàng tạo ra khoảng cách bạn đã thấy tới đâu.
:::
