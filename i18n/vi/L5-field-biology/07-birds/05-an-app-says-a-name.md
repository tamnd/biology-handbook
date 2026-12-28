---
title: Ứng dụng nói một cái tên
source: content/L5-field-biology/07-birds/05-an-app-says-a-name.md
source_hash: "f1488496"
translator: agent:l5-ch07
reviewed_by: ""
---

Bạn giơ điện thoại lên, và một cái tên sáng lên: "Chích chòe than". Bạn không thấy con chim nào, và ứng dụng không nói vì sao nó biết. Bạn có ghi cái tên ấy vào sổ không?

Một chương trình như thế đã học từ nhiều bản ghi âm mà con người đã gọi tên. Nó đổi âm thanh mới thành ảnh phổ rồi tìm những khuôn mẫu nó từng gặp. Sau đó nó đưa ra các tên, mỗi tên kèm một con số từ 0 đến 1. Con số ấy là điểm của chương trình. Nó không phải là xác suất cái tên ấy đúng.

## Hai cách sai

Một danh sách tên có thể hỏng theo hai cách. Nó có tên của những con chim không hề ở đó: [tên nhầm]{.idx}. Và nó thiếu những con chim có ở đó: [chim bị bỏ sót]{.idx}. Vậy cần hai con số để tả một danh sách. Bao nhiêu tên trong đó là đúng? Trong số chim có ở đó, nó có được bao nhiêu?

::: example ex:l5-07-two-numbers (Hai con số cho một danh sách)
Trong một thử nghiệm ở Munich, các chuyên gia tìm thấy 24 loài trong các bản ghi âm của một nơi. Với các thiết lập tốt nhất, một chương trình nêu 20 loài, và 19 loài trong đó là đúng [@fairbairn2025].

Trong các tên nó đưa ra, $19 / 20 = 0.95$ là đúng. Trong số loài có ở đó, nó có $19 / 24 = 0.79$, đã làm tròn. Năm loài bị bỏ sót, vì $24 - 19 = 5$.

Lần nào cũng hãy hỏi cả hai con số.
:::

## Các thử nghiệm đã thấy gì

::: evidence ev:l5-07-app-and-person (Ứng dụng và con người dưới cùng một cái cây)
*Câu hỏi.* Ứng dụng miễn phí Merlin có gọi tên chim qua âm thanh giỏi bằng một người đã luyện tập không?

*Phương pháp.* Cullen Goodman và cộng sự đứng ở mười điểm trong một khu rừng ở bang Maine, từ tháng 7 đến tháng 10 năm 2023. Một người ghi các loài chim trong ba phút trong khi điện thoại chạy ứng dụng ngay bên cạnh, 144 lần.

*Đối chứng.* Sau đó một chuyên gia nghe lại các bản ghi âm.

*Kết quả.* Trong 382 bản ghi của người, 351 là đúng, tức là 92 trên 100. Trong 222 bản ghi của ứng dụng, 192 là đúng, tức là 86 trên 100. Ứng dụng nêu 12 loài không có ở đó, còn người nêu một loài [@goodman2025].

*Loại trừ.* Kết quả loại trừ ý nghĩ rằng ứng dụng có thể thay cho con người: nó còn bỏ sót nhiều chim. Với quạ, nó có 7 bản ghi so với 36.

*Còn bỏ ngỏ.* Những bản ghi của người mà không bản ghi âm nào kiểm tra được thì được tính là đúng. Thử nghiệm chỉ nói về một khu rừng, một phiên bản ứng dụng và một mùa hè.
:::

Hai chiếc điện thoại đặt cạnh nhau cho cùng một danh sách trong 30 trên 70 lần đếm. Trong 40 lần còn lại, hai danh sách khác nhau [@goodman2025].

Các thiết lập cũng có ảnh hưởng. Ở Munich, chương trình BirdNET với thiết lập có sẵn nêu 93 loài, ở nơi mà lúc đầu các chuyên gia tìm thấy 23 loài [@fairbairn2025]. Một ngưỡng điểm cao hơn bỏ đi phần lớn các tên nhầm, và bỏ luôn cả một số chim thật. @fig:l5-07-wrong-names đặt con người và ứng dụng lên cùng một trang.

::: figure fig:l5-07-wrong-names {fig=l5-07-wrong-names width=1 alt="Sáu thanh chỉ số tên sai trên mỗi trăm. Bản ghi âm có các loài chim đã biết: một người mới 49, hai người mới 39, một chuyên gia 10, hai chuyên gia 3. Mười điểm trong một khu rừng: một người có tập 8, ứng dụng 14."}
Số tên sai trên mỗi trăm, từ hai thử nghiệm. Bốn thanh trên lấy từ các bản ghi âm có các loài chim đã biết [@strickfaden2020], hai thanh dưới từ một khu rừng [@goodman2025]. Chỉ so các thanh trong cùng một thử nghiệm: loài chim, nơi chốn và người chấm đều khác nhau.
:::

Ta dễ muốn so người mới với ứng dụng. Hình này không trả lời được câu ấy. Các ứng dụng cũng thay đổi mỗi năm, và một thử nghiệm chỉ nói về phiên bản, nơi chốn và mùa của nó.

## Một gợi ý cần kiểm tra

Hãy đặt năm câu hỏi cho cái tên.

1. **Có đáng gặp nó ở đây không?** Xem danh sách của nơi bạn ở vào tháng này. Một cái tên hiếm cần nhiều lí do hơn, như @ex:l5-07-egrets đã cho thấy.
2. **Nó có trở lại không?** Một cái tên trong một giây là yếu. Cùng cái tên ấy năm lần trong một phút thì tốt hơn. Đó không phải là bằng chứng, vì cùng một lỗi có thể đến năm lần.
3. **Lời có khớp không?** So với ghi chép của chính bạn, viết trước khi nhìn màn hình.
4. **Bạn có nhìn thấy nó không?** Đến gần cái cây và nhìn cho đến khi thấy cái mỏ mở ra.
5. **Bạn viết gì?** "Ứng dụng, không thấy chim, 1 trên 3" là một bản ghi trung thực. Cái tên mà thiếu phần này thì không.

Ứng dụng cũng chỉ cho bạn những giọng bạn chưa để ý. Trong khu rừng ở Maine, bốn loài chỉ do ứng dụng tìm thấy, và tám loài chỉ do người tìm thấy [@goodman2025].

**Mười phút.** Ngồi bên cửa sổ hoặc trong công viên. Trong năm phút hãy viết từng giọng bạn nghe, bằng tên hoặc bằng lời. Điện thoại của bạn cũng nghe, úp mặt xuống. Rồi so hai danh sách. Đi qua từng cái tên mà chỉ một bên có, với năm câu hỏi ở trên. Trước khi chia sẻ một bản ghi âm, hãy tắt vị trí của nó nếu nó được ghi ở nhà bạn.

::: check chk:l5-07-score
Ứng dụng đưa ra "Oanh châu Âu, 0,9". Một người bạn nói: "Vậy là cứ mười lần thì nó đúng chín." Bạn trả lời thế nào?
:::

::: check chk:l5-07-raise-the-limit
Bạn nâng ngưỡng điểm từ 0,1 lên 0,8. Điều gì xảy ra với các tên nhầm, và với chim bị bỏ sót? Khi nào bạn chọn ngưỡng thấp?
:::
