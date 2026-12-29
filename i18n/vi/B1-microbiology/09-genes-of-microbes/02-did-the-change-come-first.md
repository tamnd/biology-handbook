---
title: Thay đổi có đến trước không?
source: content/B1-microbiology/09-genes-of-microbes/02-did-the-change-come-first.md
source_hash: "b3f9447a"
translator: agent:b1-ch09
reviewed_by: ""
---

Một ống *E. coli* đục vì đầy tế bào. Có người thêm vào một loại virus tấn công vi khuẩn, gọi là *thực khuẩn thể*, hay ngắn gọn là *phage*. Vài giờ sau ống trong lại: các tế bào đã vỡ. Sáng hôm sau hãy nhìn lại, và nó lại đục. Vài tế bào đã đề kháng, và các tế bào con của chúng làm đầy ống.

Những người quan sát điều này vào khoảng năm 1940 có hai cách giải thích. Hoặc phage đã làm cho vài tế bào trở nên đề kháng, hoặc vài tế bào đề kháng đã có sẵn từ trước. Tập G1 đã kể Salvador Luria và Max Delbrück kiểm tra hai cách ấy ra sao, và điều gì rút ra cho mọi sự sống: đột biến không nhắm vào đích nào. Ở đây bạn thấy những số đếm mà từ đó họ kết luận, rồi một phép thử thứ hai không cần tính toán gì.

## Hai mươi mẻ cấy và một mẻ cấy

Trước hết là các tiên đoán. Hãy để nhiều mẻ cấy nhỏ lớn lên, mỗi mẻ từ vài tế bào và mỗi mẻ riêng một ống. Rồi đặt một mẫu của mỗi mẻ lên một đĩa phủ phage, và đếm các khuẩn lạc sống sót.

Nếu phage gây ra thay đổi, mỗi tế bào trên mỗi đĩa có cùng một xác suất nhỏ vào cùng một lúc. Khi ấy các số đếm giống như giọt mưa rơi trên những viên gạch bằng nhau: với một số đếm Poisson, phương sai gần bằng trung bình.

Nếu thay đổi đến sớm hơn, trong lúc sinh trưởng, thì điều quan trọng là nó đến *khi nào*. Một thể đột biến nảy sinh trong giờ cuối để lại một hoặc hai tế bào con. Một thể đột biến nảy sinh sớm để lại cả một gia đình. Vì thế phần lớn các mẻ cấy cho ít hoặc không có khuẩn lạc, và đây đó có một mẻ cho cả một trận lũ.

::: evidence ev:b1-09-real-counts (Các số đếm của Luria và Delbrück)
*Câu hỏi.* Tính đề kháng với phage nảy sinh khi tế bào gặp phage, hay trước đó?

*Phương pháp.* Hai mươi mẻ cấy *E. coli* lớn lên song song, mỗi mẻ từ vài tế bào. Một mẫu của mỗi mẻ được đặt lên đĩa riêng có phage [@luria1943].

*Đối chứng.* Mười mẫu được lấy từ một mẻ cấy duy nhất, trong một thí nghiệm khác của cùng loạt, và đặt lên mười đĩa có phage. Điều này cho thấy chính việc lấy mẫu làm số đếm dao động bao nhiêu. @fig:b1-09-fluctuation có cả hai loạt.

*Kết quả.* Hai mươi mẻ cấy cho 1, 0, 3, 0, 0, 5, 0, 5, 0, 6, 107, 0, 0, 0, 1, 0, 0, 64, 0 và 35 khuẩn lạc. Mười mẫu của một mẻ cấy cho 14, 15, 13, 21, 15, 14, 26, 16, 20 và 13.

*Loại trừ.* Nếu phage gây ra thay đổi, hai mươi mẻ cấy sẽ không dao động nhiều hơn mười mẫu. Chúng dao động nhiều hơn hẳn. Vậy các tế bào đề kháng đã có trước phage.

*Còn bỏ ngỏ.* Các số đếm không cho biết thay đổi trong DNA là gì, và chúng chỉ nói về tính trạng này. Năm 1988, John Cairns và các cộng sự hỏi liệu tế bào bị đói có thể khác không [@cairns1988]. Tập G1 đã kể câu hỏi ấy đi tiếp ra sao.
:::

::: figure fig:b1-09-fluctuation {fig=b1-09-fluctuation width=1 alt="Hai biểu đồ cột có cùng thang khuẩn lạc từ 0 đến 110. Hình a, hai mươi mẻ cấy, mỗi mẻ một mẫu: mười một cột bằng không, sáu cột từ 1 đến 6, và ba cột cao, 107, 64 và 35. Hình b, một mẻ cấy với mười mẫu: mười cột từ 13 đến 26."}
Khuẩn lạc của các tế bào đề kháng. Trong hình (a), mỗi cột là một mẻ cấy lớn lên riêng rẽ. Trong hình (b), mỗi cột là một mẫu của cùng một mẻ cấy. Vẽ từ các số đếm trong bài báo [@luria1943].
:::

::: example ex:b1-09-variance-by-hand (Hai phương sai)
*Một mẻ cấy, mười mẫu.* Trung bình là $167/10 = 16.7$. Phương sai mẫu, tức tổng bình phương khoảng cách đến trung bình chia cho chín, là $164.1/9 = 18.2$. Nó gần bằng trung bình, như may rủi cho.

*Hai mươi mẻ cấy.* Trung bình là $227/20 = 11.35$. Phương sai mẫu là $14290.55/19 = 752$, tức gấp 66 lần trung bình.

*Ai tạo ra sự khác biệt?* Mẻ cấy có 107 khuẩn lạc góp $(107 - 11.35)^2 = 9149$ vào tổng bình phương. Đó là 64 phần trăm của cả tổng. Một thể đột biến sớm trong một ống gánh phần lớn kết quả.
:::

Đừng vứt số 107 đi như một sai sót. Ở đây giá trị khác thường ấy là điều mà một trong hai ý tưởng đã tiên đoán.

## Một con dấu bằng nhung

Năm 1952, Joshua và Esther Lederberg tìm ra một phép thử mà bạn nhìn được bằng mắt. Họ ấn một đĩa đầy khuẩn lạc lên một miếng nhung. Các sợi vải nhặt vài tế bào của mỗi khuẩn lạc, đúng ở vị trí của nó. Rồi họ lần lượt ấn những đĩa mới lên chính miếng nhung ấy. Mỗi đĩa mới là một bản in của đĩa đầu tiên.

::: evidence ev:b1-09-velvet (Những tế bào đề kháng chưa bao giờ gặp phage)
*Câu hỏi.* Các khuẩn lạc đề kháng có mặt trước phage, ở những vị trí cố định trên đĩa, hay không?

*Phương pháp.* Một đĩa có nhiều khuẩn lạc và không có phage là đĩa gốc. Bằng nhung, nó được in lên nhiều đĩa phủ phage [@lederberg1952].

*Đối chứng.* Các bản in được làm từ cùng một đĩa gốc. Nếu phage làm tế bào đề kháng một cách ngẫu nhiên, mỗi bản in phải có vài khuẩn lạc của nó ở những vị trí khác nhau.

*Kết quả.* Vài khuẩn lạc đề kháng đứng ở cùng những vị trí trên các bản in. Sau đó hai nhà Lederberg quay lại những vị trí ấy trên đĩa gốc, nơi các tế bào chưa bao giờ gặp phage, và ở đó họ tìm thấy tế bào đề kháng.

*Loại trừ.* Phage không thể gây ra thay đổi ở những tế bào mà nó chưa hề chạm tới. Nó chỉ cho thấy tế bào nào đã có thay đổi ấy.

*Còn bỏ ngỏ.* Phép thử dùng được cho một thay đổi đã có sẵn. Nó không cho biết những thay đổi như thế nảy sinh thường xuyên đến đâu. Chúng tôi biết bài báo qua bản tóm tắt và qua những lời kể về sau, nên không đưa ra số đếm nào.
:::

Vậy đĩa có phage là một cái rây. Nó giữ lại phần lớn các tế bào và cho qua những tế bào vốn đã phù hợp. Đây là [[natural-selection>]] nhìn thấy trong một cái đĩa, và Tập E1 xây tiếp trên đó.

## Đột biến làm được bao nhiêu?

Lỗi sao chép thì hiếm, nhưng vi sinh vật thì nhiều. Ở *E. coli*, cứ khoảng một nghìn tế bào thì có một tế bào nhận một đột biến mới mỗi lần nó phân chia [@lee2012].

::: estimate est:b1-09-mutants-in-a-spoon (Những đột biến mới trong một mililít)
*Điều đã biết.* Một mẻ cấy *E. coli* đục có khoảng $10^9$ tế bào trong một mililít [@milo2015]. Cứ khoảng một nghìn lần phân chia thì có một lần mang đến một đột biến mới.

*Phép tính.* Để có $10^9$ tế bào từ vài tế bào, cần gần $10^9$ lần phân chia. Chúng mang đến khoảng $10^9/10^3 = 10^6$ đột biến mới.

*So sánh.* Hệ gene có 4,6 triệu chữ cái, và mỗi chữ có thể đổi thành ba chữ khác, tức có 14 triệu thay đổi đơn khác nhau. Trong \qty{14}{ml} mẻ cấy đã có số đột biến ngang với số thay đổi đơn có thể có.
:::

Vậy một bình nhỏ chứa gần như mọi thay đổi của một chữ cái. Vì thế tính đề kháng chỉ cần đổi một chữ cái có thể xuất hiện trong vài ngày. Nhưng hãy nghĩ lại về vi khuẩn đường ruột cắt được porphyran. Enzyme mới của nó có vài trăm amino acid theo một thứ tự nhất định. Không thay đổi đơn nào của một chữ cái viết ra được một gene như thế, và không cái rây nào tìm thấy nó nếu nó không có ở đó. Gene ấy đã được làm sẵn, trong một tế bào khác. Ba mục tiếp theo nói về cách nó có thể di chuyển.

::: check chk:b1-09-which-is-sampling
Một sinh viên lặp lại thí nghiệm và có các số đếm này (số đặt ra): 12, 9, 15, 11, 13, 10. Chúng đến từ sáu mẻ cấy, hoặc từ sáu mẫu của một mẻ cấy. Bạn nghĩ là trường hợp nào, và vì sao?
:::

::: check chk:b1-09-late-and-early
Hai mẻ cấy kết thúc với cùng một số tế bào. Ở mẻ này một thể đột biến đề kháng nảy sinh ba lần nhân đôi trước khi kết thúc, ở mẻ kia là bảy lần. Cuối cùng mỗi mẻ có bao nhiêu tế bào đề kháng, nếu tất cả chúng đều sống và phân chia?
:::
