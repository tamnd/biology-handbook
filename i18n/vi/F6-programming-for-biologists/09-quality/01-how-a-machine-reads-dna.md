---
title: Máy đọc DNA như thế nào
source: content/F6-programming-for-biologists/09-quality/01-how-a-machine-reads-dna.md
source_hash: "c5e426c1"
translator: agent:f6-ch09
reviewed_by: ""
---

Phage lambda có một cái đầu, một cái đuôi và không có cách nào để tự kiếm ăn. Nó đậu lên một vi khuẩn và đưa DNA của mình vào trong, rồi vi khuẩn dựng các phage mới theo DNA ấy.

Đây là những gì bạn cần từ Chương 8, Trình tự. [[dna>|DNA]] là một phân tử dài và mảnh, dọc theo nó là một hàng các phần nhỏ, gọi là base. Có bốn loại, gọi là A, C, G và T, và thứ tự của chúng mang thông tin, như thứ tự các chữ cái trong một từ. Một sợi thứ hai nằm cạnh sợi thứ nhất, và các base chạm nhau thành cặp: A đứng đối diện T, và C đứng đối diện G. Vì thế mỗi sợi giữ thông tin cho sợi kia. Trên giấy, ta viết thứ tự ấy ra thành [[sequence-as-text|trình tự dưới dạng văn bản]], mỗi base một chữ cái.

Một base chỉ rộng vài nguyên tử. Không kính hiển vi quang học nào cho thấy nó. Vậy một chiếc máy đọc nó bằng cách nào?

## Những bức ảnh theo vòng

Máy không nhìn một sợi dài từ đầu này sang đầu kia. Trước hết DNA được cắt thành các đoạn ngắn. Mỗi đoạn được gắn vào một tấm kính và sao chép ngay tại chỗ, cho tới khi có đến 1 000 bản sao giống nhau chen trong một đốm nhỏ xíu [@schirmer2015]. Một đốm rộng khoảng 0,001 mm [@bentley2008], và có hàng triệu đốm như thế. Các bản sao cùng phát sáng, vì một bản thì quá mờ.

Rồi việc đọc bắt đầu. Máy đọc bằng cách dựng: nó cho một sợi đối tác mới mọc dọc theo từng bản sao, mỗi vòng một base. @fig:f6-09-pictures-in-rounds cho thấy các bước.

::: mechanism mech:f6-09-pictures-in-rounds (Một vòng, một chữ cái)
1. **Thêm.** Máy rửa tấm kính bằng bốn loại vật liệu có màu, mỗi màu cho một trong bốn chữ A, C, G và T. Loại khớp với chữ cái kế tiếp thì gắn vào, và một cái chặn nhỏ trên nó làm sợi dừng lại, để chỉ một phần được thêm vào và không hơn.
2. **Chụp ảnh.** Một tia laser chiếu sáng tấm kính. Mỗi đốm sáng lên với màu của phần vừa được thêm.
3. **Làm sạch.** Chất màu và cái chặn được gỡ đi, và vòng sau có thể bắt đầu.
4. **Nhiều vòng sau.** Ở vài bản sao có một vòng đã hỏng, hoặc hai phần được thêm trong cùng một vòng. Các bản sao này giờ chậm hoặc nhanh hơn một bước, và đốm cho thấy một màu pha trộn.

::: figure fig:f6-09-pictures-in-rounds {fig=f6-09-pictures-in-rounds width=1 alt="Bốn khung, mỗi khung có ba bản sao của một đoạn DNA trên tấm kính, một mạch mới đang mọc cạnh từng bản, và ánh sáng của đốm ở bên dưới. Vòng 1: một chữ A có màu nằm cạnh chữ cái đầu tiên, T, của mỗi bản sao. Chụp ảnh: đốm có màu của A. Làm sạch: chất màu đã mất. Nhiều vòng sau: hai bản sao đang ở chữ C, bản thứ ba chậm một bước ở chữ G, và đốm cho thấy hai màu."}
Đọc bằng cách dựng. Ba bản sao thay cho hàng trăm bản trong một đốm thật. Ở khung cuối, một bản sao đã chậm một bước, và nó thêm màu sai vào ánh sáng.
:::
:::

## Từ ánh sáng tới chữ cái, tới mức ngờ

Bây giờ hãy làm việc của máy bằng tay, với bốn vòng của một đốm, một ví dụ với các con số tự đặt. Mỗi con số là phần ánh sáng, tính bằng phần trăm, có màu của chữ cái ấy.

| Vòng | A | C | G | T | Chữ cái của bạn | Mức ngờ của bạn |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 1 | 96 | T | gần như không |
| 40 | 3 | 91 | 4 | 2 | C | nhỏ |
| 120 | 12 | 5 | 74 | 9 | G | vừa |
| 150 | 41 | 8 | 38 | 13 | A | lớn |

Bạn viết một chữ cái cho mỗi hàng, nhưng bốn chữ cái ấy không đáng tin như nhau. Ở vòng 150, ánh sáng nghiêng về G gần bằng nghiêng về A. Nếu bạn chỉ viết chữ A trần, bạn vứt bỏ điều đã biết ấy. Vì vậy máy viết chữ cái và đặt mức ngờ bên cạnh, cho từng chữ cái của từng đốm.

Hàng chữ cái lấy từ một đốm là một **đoạn đọc trình tự**: văn bản mà máy đưa ra cho một đoạn DNA, tới chỗ nó đã đọc được. Ta gọi tắt là "đoạn đọc".

Một đoạn đọc là một phép đo. Giữa các base trong giọt nước và các chữ cái trong tệp có những lỗi của hoá học, của ánh sáng và của việc sao chép.

Dữ liệu của chúng ta là 1 000 đoạn đọc đầu tiên của một tệp công khai. Phòng thí nghiệm lấy DNA của phage lambda, nuôi trong vi khuẩn *Escherichia coli*, làm đối chứng cho một phương pháp mới [@foley2023]: một mẫu mà bạn đã biết đáp án. Máy đọc mỗi đoạn từ cả hai đầu. Ta có các đoạn đọc của đầu thứ hai, mỗi đoạn 154 chữ cái. Ở loại máy này, lần đọc thứ hai thường có nhiều lỗi hơn lần đầu [@schirmer2015], nên sẽ có thứ để tìm.

::: check chk:f6-09-copies
Vì sao máy tạo hàng trăm bản sao của mỗi đoạn, và các bản sao mang theo loại lỗi mới nào?
:::
