---
title: Một thế giới nhỏ cho biết được gì
source: content/F6-programming-for-biologists/12-a-small-world/06-what-a-small-world-can-tell.md
source_hash: "736fa718"
translator: agent:f6-ch12
reviewed_by: ""
---

Lưng con thằn lằn là một mê cung xanh và đen, và một chương trình có thể vẽ một mê cung xanh và đen. Bạn đã giải thích được con thằn lằn chưa?

Chưa. Một mê cung có thể sinh ra từ nhiều quy tắc, và mắt bạn thì dễ tính.

## Danh sách những thứ bạn đã bỏ ra ngoài

Một thế giới nhỏ có đúng với sự sống hay không là tuỳ bạn đưa gì vào và bỏ gì ra. Vậy hãy viết một danh sách trước khi viết kết quả. Đây là danh sách cho 12 bản sao của một gene.

| Ta đã giả định | Trên một hòn đảo có sự sống |
| --- | --- |
| số bản sao luôn là 12 | năm tốt và năm xấu, sinh và chết |
| mỗi bản sao có xác suất như nhau | có bố mẹ sinh nhiều con, có bố mẹ không có con nào |
| không bản sao nào từ ngoài tới | thỉnh thoảng một con vật tới đảo |
| không chữ cái nào thay đổi khi được sao chép | thỉnh thoảng việc sao chép mắc một lỗi |

Mỗi dòng là một câu hỏi cho chương trình: đổi đúng quy tắc này, để yên các quy tắc khác, và xem kết quả có còn đúng không. Nếu đổi hai quy tắc cùng lúc, bạn sẽ không biết quy tắc nào đã gây ra thay đổi.

Đừng tin một lần chạy. Hãy chạy thế giới ấy với nhiều số mầm, báo cáo độ phân tán như với một mẫu, và nói bạn đã chạy bao nhiêu số mầm. Có một khuôn mẫu chung để mô tả các mô hình dựa trên tác tử. Trong số nhiều điều, nó hỏi tác tử nào làm gì, và theo thứ tự nào [@grimm2020].

## Một thế giới nhỏ gặp 107 cái chai

Phép thử tốt nhất là so sánh với những con số lấy từ sự sống. Peter Buri đã làm với ruồi giấm điều mà chương trình của bạn làm. Có 107 cái chai, mỗi chai có 16 con ruồi ở mỗi thế hệ, tức là 32 bản sao của một gene. Lúc đầu, 16 trong 32 bản sao thuộc một biến thể và 16 bản thuộc biến thể kia. Sau 19 thế hệ, 58 chai chỉ còn một biến thể, và 49 chai vẫn có cả hai [@buri1956].

Hãy để chương trình chơi đúng như thế, 1 000 lần, để ta thấy độ phân tán. Với mỗi số bản sao (`copies`), bảng cho biết số thế giới còn cả hai biến thể: trung bình, ít nhất, nhiều nhất.

```text file=examples/F6/c12bottles/session.txt region=run
$ go run .
seed 1, 1000 sets of 107 worlds, 19 generations
copies  worlds with both variants: mean, least, most
    32                             82.1     70    94
    18                             50.3     33    68
```

Dòng của 32 bản sao nói rằng trung bình 82,1 trong 107 thế giới vẫn có cả hai biến thể, và trong 1 000 bộ chai không lần nào ít hơn 70. Đàn ruồi có 49. Vậy thế giới nhỏ với 32 bản sao không khớp. Một điều mà ta giả định hẳn là sai với đàn ruồi, và dòng thứ hai của danh sách là điều đáng ngờ nhất. Nếu một vài con ruồi là bố mẹ của phần lớn con non, thì số bản sao thật sự được tính ít hơn 32. Buri tính ra rằng các chai của ông cư xử như những quần thể lí tưởng gồm khoảng 9 con ruồi [@buri1956]. Như vậy là 18 bản sao, và với 18 bản sao chương trình cho trung bình 50,3, từ 33 đến 68. Con số 49 của đàn ruồi nằm gọn bên trong.

Điều này có chứng minh rằng đàn ruồi theo các quy tắc của ta với 18 bản sao không? Không. Con số 18 được tính ra từ chính những cái chai này, nên nó phải khớp, ít hay nhiều. Để thử các quy tắc, hãy lấy con số từ một thí nghiệm và dự đoán một thí nghiệm khác.

## Trông giống chưa phải là chứng minh

::: evidence ev:f6-12-lizard-scales (Quy tắc cho một vảy có cho ra tấm da thật không?)
*Câu hỏi.* Một vảy đổi màu với một xác suất phụ thuộc vào màu của các vảy hàng xóm. Quy tắc này có cho ra hoa văn của một con thằn lằn đốm đang sống không?

*Phương pháp.* Các xác suất được đếm từ những lần quét lặp lại trên các con vật. Sau đó một chương trình bắt đầu từ hoa văn của con thằn lằn non và tạo ra 5 000 hoa văn trưởng thành với các xác suất này [@jahanbakhsh2022].

*Đối chứng.* Mỗi hoa văn do chương trình tạo ra được so với tấm da đã quét của chính con vật ấy khi trưởng thành, trên cả tấm da và từng vảy một.

*Kết quả.* Trên cả tấm da, các hoa văn trông đúng: số hàng xóm của mỗi màu khớp tốt. Nhưng trông giống hơn không có nghĩa là khớp hơn ở từng vảy. Một mô hình trong đó màu thay đổi từng chút một dự đoán các vảy riêng lẻ tốt hơn.

*Loại trừ.* Nó loại trừ ý tưởng rằng một hoa văn trông đúng thì có màu đúng ở mỗi chỗ. Hàng nghìn tấm da khác nhau đều có thể trông đúng.

*Còn bỏ ngỏ.* Không mô hình nào cho đúng mọi vảy. Các tác giả gợi ý rằng những sai số nhỏ khi đo màu của tấm da non, và độ dày không đều của nó, giải thích phần lớn những gì còn lại.
:::

Vậy quy tắc cho bạn biết vì sao tấm lưng là một mê cung. Nó không cho bạn biết vì sao chiếc vảy này màu xanh.

Hãy hỏi ba câu với mỗi thế giới nhỏ.

1. Kết quả nào được đưa vào, và kết quả nào tự sinh ra? Nếu quy tắc nói "hãy ở trong đàn", thì việc có các đàn không phải là phát hiện.
2. Một quy tắc khác có cho cùng bức tranh ấy không? Hãy tìm một con số phân biệt được hai quy tắc.
3. Phải thấy gì trong sự sống thì mới cho thấy thế giới này sai?

::: check chk:f6-12-put-in-or-came-out
Điều nào sau đây được đưa vào thế giới của đàn ốc, và điều nào tự sinh ra?

1. Một ô trống mọc lại với xác suất 0,05.
2. Các ô trống nằm thành những dải quanh co.
3. Một con ốc ở lại bên trong tấm kính.
4. Ốc bò để lại nhiều màu xanh hơn ốc nhảy.
:::
