---
title: Xung thần kinh
source: content/F5-mathematical-models-in-biology/11-the-spike/index.md
source_hash: "c6ce16d6"
translator: agent:f5-ch11
reviewed_by: ""
---

::: figure fig:f5-11-opening-plate {fig=f5-11-opening-plate width=1 alt="Bên trái, một con mực nhỏ với hai đường mảnh chạy dọc thân. Ở giữa, một đoạn ngắn của sợi thần kinh khổng lồ được vẽ phóng to, có một dây dẫn bên trong. Bên phải, hai đồ thị từ 0 đến 6 mili giây. Phía trên, điện thế bắt đầu ở 15, vọt lên 105 mili vôn lúc 1,2 mili giây, tụt xuống âm 11 rồi từ từ trở lại. Phía dưới, độ dẫn sodium tăng trước, đến 33, rồi giảm; độ dẫn potassium tăng sau, đến 13."}
Một con mực, một đoạn sợi thần kinh khổng lồ của nó được vẽ to hơn nhiều, và một xung. Hai độ dẫn vẽ bên dưới là nguyên nhân của xung: sodium trước, potassium sau. Các đường cong được tính từ các phương trình của chương này, cho một dây thần kinh ở 6,3 °C.
:::

Năm 1951, máy tính của trường đại học ở Cambridge ngừng chạy nửa năm, mà Andrew Huxley thì có một bài toán không thể chờ. Trên bàn là bốn phương trình. Nếu chúng đúng, chúng sẽ vẽ ra xung của dây thần kinh mực: cao bao nhiêu, dài bao lâu, chạy nhanh cỡ nào. Nếu chúng sai, nhiều năm làm việc sẽ phải bắt đầu lại. Vậy là Huxley giải chúng bằng một máy tính cơ học có tay quay. Một xung đang chạy tốn khoảng ba tuần quay tay [@schwiening2012].

Đường cong hiện ra có hình dạng của xung trong dây thần kinh sống. Tốc độ tính được là 18,8 mét trên giây. Còn chính dây thần kinh ấy đã truyền xung với tốc độ 21,2 [@hodgkin1952]. Không con số nào trong các phương trình được chọn để có kết quả này.

Alan Hodgkin và Andrew Huxley không biết cái gì cho sodium đi vào. Chưa ai từng thấy một [[ion-channel>|kênh ion]], và bài báo của họ nói rằng bề dày và thành phần của màng còn chưa biết. Làm sao bốn phương trình dự đoán được hình dạng và tốc độ của xung thần kinh trước khi có người thấy thứ mà chúng mô tả? Chương này đi theo câu trả lời. Nó kết thúc ở điều mà các phương trình *không* nói được.

Bạn cần phương trình của sự thay đổi trong Chương 3, Tốc độ thay đổi, và đủ kiên nhẫn cho một bảng nhỏ. Bạn không cần máy tính.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ một màng thành một mạch điện, và viết phương trình của nó;
- nói vì sao giữ yên điện thế thì thấy được các độ dẫn;
- chạy phương trình của một cổng bằng tay, và tìm mức cùng độ nhanh của nó;
- kể lại xung như một chuỗi nguyên nhân, và nói vì sao một cú đẩy nhỏ thất bại;
- tính xem tốc độ của xung phụ thuộc vào độ dày của sợi thần kinh ra sao;
- nói một đường cong khớp tốt cho biết gì về cơ chế, và còn bỏ ngỏ điều gì.

## Bạn đã sẵn sàng chưa?

Hãy trả lời các câu hỏi này trước. Nếu một câu không trả lời được, hãy đọc lại nơi được nêu tên sau câu hỏi. Đáp án nằm ở đầu phần lời giải.

::: check chk:f5-11-ready
1. Một kênh ion cho thứ gì đi qua màng, và các ion đi theo chiều nào? (Tập C1, Chương 6.)
2. Trong hai ion sodium và potassium, ion nào đậm đặc hơn ở bên trong tế bào? (Tập C1, Chương 6.)
3. Các vật vào một cái hộp với tốc độ $k$, và mỗi vật mất đi với tốc độ $g$. Hãy viết phương trình cho số vật $x$ và tìm mức nghỉ của nó. (Chương 3, Tốc độ thay đổi.)
4. Khoảng cách từ một đại lượng đến mức của nó giảm theo $e^{-t/\tau}$ với $\tau = 2$ ms. Còn lại phần nào của khoảng cách sau 2 ms, và sau 4 ms? (Chương 3, Tốc độ thay đổi.)
5. Một điện trở 10 ôm mắc vào một nguồn 5 vôn. Dòng điện chạy qua là bao nhiêu? (Vật lí phổ thông.)
:::

## Bản đồ của chương

@fig:f5-11-chapter-map cho thấy lối đi. Nó bắt đầu ở con vật và kết thúc ở protein.

::: figure fig:f5-11-chapter-map {fig=f5-11-chapter-map width=0.9 alt="Một con đường có bảy điểm dừng xếp thành hai hàng: một con mực, một mạch điện, một bước nhảy điện thế, bốn cổng trong đó một cổng đóng, một xung, một sợi trục với mũi tên, và một kênh trong màng."}
Bảy điểm dừng. Ba điểm đầu nói về phép đo, ba điểm tiếp theo về các phương trình, và điểm cuối về bằng chứng đến sau.
:::

## Hãy dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Bạn đẩy điện thế của một dây thần kinh đang nghỉ lên 6 mV, rồi lần sau lên 7 mV. Hãy vẽ hai đáp ứng mà bạn chờ đợi. Chúng gần như nhau, hay khác hẳn nhau?
2. Hai sợi thần kinh có cùng một loại màng, nhưng một sợi dày gấp bốn lần sợi kia. Xung của nó nhanh bằng, nhanh gấp hai, gấp bốn hay gấp mười sáu lần?

@sec:running-the-four-equations trả lời câu hỏi thứ nhất, và @sec:how-fast-the-spike-runs trả lời câu hỏi thứ hai.
