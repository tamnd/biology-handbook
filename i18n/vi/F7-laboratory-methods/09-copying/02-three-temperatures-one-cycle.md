---
title: Ba nhiệt độ, một chu kì
source: content/F7-laboratory-methods/09-copying/02-three-temperatures-one-cycle.md
source_hash: "0da7d129"
translator: agent:f7-ch09
reviewed_by: ""
---

Cỗ máy là một cái hộp tẻ nhạt. Nó có một khối kim loại với những hốc nhỏ để đặt ống, và khối ấy nóng lên, rồi nguội bớt, rồi ấm, rồi lại nóng. Sự khôn khéo nằm trong ống.

## Một vòng, từng bước

@fig:f7-09-first-cycles đi theo một mảnh DNA qua ba vòng. Hai mạch mà nó có từ đầu mang màu xanh trong cả sáu khung. Mọi mạch được tạo ra trong ống mang màu cam.

::: mechanism mech:f7-09-first-cycles (Ba vòng đầu tiên)
1. **Lúc đầu.** Một mảnh mạch kép. Đoạn mà bạn muốn có nằm ở giữa, giữa hai đường chấm, còn mảnh thì kéo dài ra xa ở cả hai phía.
2. **Nóng: hai mạch rời nhau.** Gần điểm sôi của nước, các liên kết hydrogen giữa hai mạch không còn giữ được nữa. Bản thân mỗi mạch thì vẫn nguyên, vì các chữ của nó treo trên một chuỗi liên kết mạnh.
3. **Nguội bớt: các mồi bắt cặp.** Hai mạch dài cần nhiều thời gian mới tìm lại được nhau. Các mồi ngắn có mặt với số lượng khổng lồ và nhanh hơn. Mỗi mạch có một mồi ngồi xuống.
4. **Ấm: enzyme lấp đầy.** Ở mỗi mồi nó thêm chữ, luôn về phía đầu 3'. Nó chạy qua đoạn cần chép rồi vượt ra ngoài, cho đến khi hết vòng. Bây giờ có hai mảnh. Mỗi mảnh có một mạch cũ và một mạch mới.
5. **Sau vòng 2.** Cả bốn mạch đã được chép. Hãy nhìn các bản sao của những mạch *cam*. Một mạch cam bắt đầu bằng một mồi, ở mép của đoạn. Bản sao của nó phải dừng ở nơi nó bắt đầu. Vậy bản sao này khởi đầu ở một đường chấm và kết thúc ở đường chấm kia: nó có độ dài đúng.
6. **Sau vòng 3.** Bây giờ trong tám mảnh có hai mảnh mà cả hai mạch đều đúng độ dài. Từ đây trở đi chúng chiếm ưu thế.

::: figure fig:f7-09-first-cycles {fig=f7-09-first-cycles width=1 alt="Sáu khung có hai đường chấm đánh dấu đoạn cần chép. 1, lúc đầu: hai mạch dài màu xanh. 2, nóng: hai mạch xanh nằm rời nhau. 3, nguội bớt: một mồi ngắn màu cam ngồi trên mỗi mạch xanh, ở hai đầu đối diện của đoạn và hướng vào nhau. 4, ấm: hai mảnh, mỗi mảnh gồm một mạch xanh và một mạch cam, và mạch cam bắt đầu ở một đường chấm rồi chạy quá đường kia. 5, sau vòng 2: bốn mảnh, và hai mạch cam kéo từ đường chấm này đến đường chấm kia. 6, sau vòng 3: tám mảnh, và hai mảnh trong đó gồm hai mạch như thế."}
:::
:::

Vì sao cần ba nhiệt độ mà không phải một? Vì ba việc ấy đòi hỏi những điều khác nhau. Việc tách mạch cần nóng. Việc bắt cặp cần mát, vì trong nước nóng mồi lại rơi ra. Còn enzyme thì có một nhiệt độ ở đó nó nhanh nhất. Cỗ máy đi vòng quanh ba nhiệt độ ấy, và một lượt đi là một *vòng* hay một *chu kì*.

::: definition def:f7-09-pcr (Phản ứng chuỗi polymerase) {lean="none: the name of a method"}
Phản ứng chuỗi polymerase, hay **PCR**, tạo ra nhiều bản sao của đoạn DNA nằm giữa hai mồi. Trong mỗi chu kì, nhiệt tách hai mạch, các mồi bắt cặp với chúng, và một DNA polymerase dựng một mạch mới từ mỗi mồi. Các mạch mới lại làm mẫu chép trong chu kì sau.
:::

Câu cuối cùng chứa chữ *chuỗi*. Cái mà chu kì này tạo ra thì chu kì sau chép lại. Mạch được chép gọi là *khuôn*.

## Bao nhiêu mảnh là đúng?

Có phải mọi bản sao đều có độ dài đúng ngay từ vòng đầu? Hãy đi theo các mạch, vì khi mọi việc trôi chảy thì mỗi mạch được chép một lần trong mỗi vòng.

Có ba loại. Hai mạch *cũ* dài ở cả hai đầu. Bản sao của một mạch cũ bắt đầu ở một mồi và chạy quá đoạn cần chép: nó đúng ở một đầu, vậy hãy gọi nó là *đúng một nửa*. Bản sao của một mạch đúng một nửa thì đúng ở cả hai đầu. Và bản sao của một mạch đúng lại là một mạch đúng.

Trong mỗi vòng, hai mạch cũ cho hai mạch đúng một nửa, không hơn. Vậy sau $n$ vòng có $2n$ mạch như thế. Tất cả các mạch còn lại, trừ hai mạch cũ, đều đúng.

::: example ex:f7-09-right-pieces (Đếm các mảnh đúng trong các vòng từ 1 đến 5)
Bắt đầu với một mảnh kép, và cho mỗi mạch được chép trong mỗi vòng. Sau $n$ vòng có $2^n$ mảnh.

Mỗi mảnh có một mạch từng là khuôn trong vòng cuối, và một mạch mới. Một mảnh đúng ở cả hai mạch khi khuôn của nó là một mạch đúng. Vậy hãy đếm các mạch đúng *trước* vòng cuối. Lúc ấy, sau $n-1$ vòng, có $2^n$ mạch, trong đó 2 mạch cũ và $2(n-1)$ mạch đúng một nửa. Còn lại $2^n - 2 - 2(n-1) = 2^n - 2n$ mạch đúng.

Sau vòng 3: $2^3 - 2 \times 3 = 2$ mảnh đúng trong 8 mảnh.

Sau vòng 5: $2^5 - 2 \times 5 = 22$ mảnh đúng trong 32 mảnh.

Sau vòng 30: $2^{30} - 2 \times 30 = 1073741764$ trong $2^{30} = 1073741824$ mảnh. Số mảnh sai là 60.
:::

| Sau vòng | Số mảnh | Mạch cũ | Mạch đúng một nửa | Mạch đúng | Mảnh đúng |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | 2 | 2 | 0 | 0 |
| 2 | 4 | 2 | 4 | 2 | 0 |
| 3 | 8 | 2 | 6 | 8 | 2 |
| 4 | 16 | 2 | 8 | 22 | 8 |
| 5 | 32 | 2 | 10 | 52 | 22 |

@fig:f7-09-right-pieces cho thấy cùng phép đếm ấy. Mỗi vòng các mảnh dài tăng thêm hai, còn các mảnh đúng thì gần như tăng gấp đôi. Vì thế bản gel ở cuối cho thấy một vạch sắc nét.

::: figure fig:f7-09-right-pieces {fig=f7-09-right-pieces width=1 alt="Năm nhóm đường nhỏ, mỗi vòng một nhóm. Các mảnh đúng là những đường cam đậm, các mảnh khác là những đường nhạt dài hơn. Vòng 1: 0 trên 2 mảnh đúng. Vòng 2: 0 trên 4. Vòng 3: 2 trên 8. Vòng 4: 8 trên 16. Vòng 5: 22 trên 32."}
Mỗi đường là một mảnh kép. Các mảnh màu cam có độ dài đúng ở cả hai mạch, các mảnh nhạt có ít nhất một mạch quá dài. Lúc đầu các mảnh sai chiếm đa số. Từ vòng 5 trở đi chúng là phần nhỏ hơn.
:::

## Ai có ý tưởng, và ai làm cho nó chạy

Năm 1971 Kjell Kleppe và các cộng sự, trong phòng thí nghiệm của Gobind Khorana, viết về những mảnh DNA ngắn được một polymerase lấp đầy [@kleppe1971]. Gần cuối bài họ mô tả một kế hoạch: hai mồi, mỗi mạch một mồi, rồi tách, bắt cặp, lấp đầy, và lại đi một vòng nữa, mỗi lần với enzyme mới. Kế hoạch ấy nằm trên giấy nhiều năm. Lúc đó chưa ai đọc nhanh được các chữ của một gene, nên không ai biết phải làm mồi nào, và mỗi mồi là một công việc dài.

Đến những năm 1980 cả hai việc đã trở nên dễ. Kary Mullis và các cộng sự ở công ti Cetus lại đi đến ý tưởng ấy và làm cho nó chạy. Bài báo năm 1985, với Randall Saiki là tác giả thứ nhất, nhân một đoạn DNA người lên khoảng 220 000 lần trong 20 vòng [@saiki1985].

Còn lại một phiền toái. Enzyme đến từ *E. coli*, loài sống ở độ ấm của cơ thể. Nhiệt đủ để tách hai mạch thì phá hỏng nó. Vì vậy trong mỗi vòng phải có người mở các ống và thêm enzyme mới.

Sự giúp đỡ đến từ một công trình lặng lẽ. Năm 1969 Thomas Brock và Hudson Freeze đã mô tả một vi khuẩn từ các suối nước nóng của Yellowstone. Nó mọc tốt nhất ở 70 °C và vẫn còn mọc ở 79 °C. Họ đặt tên nó là *Thermus aquaticus* [@brock1969]. Năm 1976 DNA polymerase của nó được tinh sạch, và enzyme này làm việc tốt nhất ở 80 °C [@chien1976]. Một enzyme từ nơi như thế chịu được bước nóng. Năm 1988 nhóm ở Cetus dùng nó để sao chép [@saiki1988]. Các ống có thể đóng kín. Và bây giờ các mồi có thể bắt cặp trong nước nóng hơn, nơi chỉ sự ăn khớp tốt mới giữ được. Vì thế ít đoạn sai được chép hơn.

Từ bài báo về con vi khuẩn đến bài báo dùng enzyme của nó để sao chép là 19 năm.

::: check chk:f7-09-colours
Hãy nhìn vào ống sau vòng 2, trước khi có gì mới xảy ra. Có tám mạch. (a) Bao nhiêu mạch màu xanh? (b) Bao nhiêu mạch màu cam và đúng ở cả hai đầu? (c) Ở vòng nào thì mảnh đầu tiên có độ dài đúng ở cả hai mạch xuất hiện?
:::
