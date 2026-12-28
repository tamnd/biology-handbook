---
title: Cây mọc thành cụm
source: content/L5-field-biology/12-a-fair-sample/04-plants-in-clumps.md
source_hash: "deac98ca"
translator: agent:l5-ch12
reviewed_by: ""
---

Trên đảo Barro Colorado ở Panama có một mảnh rừng, dài 1 000 m và rộng 500 m, nơi người ta biết từng cái cây. Lần đầu trong tám lần tổng điều tra là năm 1982 [@condit2019]. Với những cây dày ít nhất 10 cm có một bảng công khai ghi số cây trong mỗi hecta của 50 hecta, tất cả 21 457 cây [@condit2002].

Ở đây bạn có thể rút một mẫu, nhân lên, rồi tra ra sự thật. Hãy lấy hai loài cây, *Gustavia superba* và *Brosimum alicastrum*. @fig:l5-12-clumped ghi các số đếm của chúng.

::: figure fig:l5-12-clumped {fig=l5-12-clumped width=1 alt="Hai bảng của cùng một ô rừng, với các hàng 1 đến 5 và các cột A đến J. Mỗi ô của bảng là một hecta và ghi số cây đếm được. Bảng trên, Gustavia superba: phần lớn các ô có 1 đến 15 cây, nhưng G1 có 247 và ô bên cạnh, H1, có 63. Bảng dưới, Brosimum alicastrum: mọi ô có 0 đến 8 cây."}
Số cây dày ít nhất 10 cm trong mỗi hecta của ô rừng trên đảo Barro Colorado, lần điều tra năm 1982. Phía bắc ở trên. Số đếm từ bảng của [@condit2002].
:::

*Brosimum* rải mỏng khắp nơi. Trung bình là $188 / 50 = 3.8$ cây mỗi hecta, và không hecta nào có hơn tám cây. *Gustavia* có trung bình $644 / 50 = 12.9$, nhưng 44 trong 50 hecta có 15 cây trở xuống. Một hecta, G1, có 247 cây, hơn một phần ba của tất cả. Bảng ghi G1 là rừng non, còn phần lớn ô rừng là rừng già.

## Hãy rút năm hecta

Bạn chỉ đủ sức làm năm hecta. Hãy rút chúng bằng các mẩu giấy, A đến J và 1 đến 5. Lấy trung bình của *Gustavia* trong năm hecta của bạn và nhân với 50. Sự thật là 644.

::: evidence ev:l5-12-five-hectares (Cùng một công việc, hai loài cây)
*Câu hỏi.* Một mẫu năm hecta tốt đến đâu với một loài cây mọc thành cụm và với một loài cây rải đều?

*Phương pháp.* Chúng tôi cho máy tính rút năm trong 50 hecta, 200 000 lần, từ bảng của [@condit2002], và lấy trung bình của mỗi lần rút.

*Đối chứng.* Cả hai loài được đếm trong cùng các hecta ở cùng một lần điều tra. Cái khác nhau là cách các cây đứng.

*Kết quả.* Với *Brosimum*, 62 trong 100 mẫu nằm trong khoảng 20 phần trăm quanh trung bình thật. Với *Gustavia* chỉ có 9 trong 100, và 79 trong 100 mẫu quá thấp.

*Loại trừ.* Rằng rắc rối đến từ thiên lệch. Mỗi hecta có cùng một cơ hội, và tính trên mọi lần rút thì trung bình là đúng.

*Còn bỏ ngỏ.* Các loài cây khác cho những tỉ lệ khác.
:::

Vì sao quá thấp, mà không quá cao với cùng số lần? Cơ hội để G1 nằm trong năm hecta là một phần mười. Chín trong mười mẫu bỏ lỡ nó, và không có G1 thì 49 hecta còn lại có trung bình $397 / 49 = 8.1$, chứ không phải 12,9. Cái mẫu thứ mười, có G1, ra quá cao và bù cho chín mẫu kia.

## Độ tản nói gì với bạn

Chính các số đếm báo trước điều này. Hãy xem chúng nằm cách trung bình bao xa. Tập F4 đo việc ấy bằng [[variance>|phương sai]]: bình phương khoảng cách từ mỗi số đếm đến trung bình, cộng lại, rồi chia cho số các số đếm trừ một.

::: example ex:l5-12-same-mean (Một trung bình, hai bãi cỏ)
*Bãi cỏ 1.* Năm số đếm tự đặt là 3, 3, 1, 4, 2. Trung bình là $13 / 5 = 2.6$. Tổng bình phương các khoảng cách là 5,2, và phương sai là $5.2 / 4 = 1.3$. Đó là một nửa của trung bình.

*Bãi cỏ 2.* Các số đếm là 0, 0, 12, 0, 1. Trung bình vẫn là $13 / 5 = 2.6$. Tổng bình phương là 111,2, và phương sai là $111.2 / 4 = 27.8$. Đó là hơn mười lần trung bình.
:::

Đây là quy tắc ngón tay cái. Nếu cây mọc ở bất cứ đâu, cây nọ không liên quan gì đến cây kia, thì phương sai của các số đếm xấp xỉ bằng trung bình của chúng. Nếu nó lớn hơn hẳn, cây mọc thành cụm. Nếu nó nhỏ hơn hẳn, cây giữ khoảng cách với nhau, như lúa cấy thành hàng. Với *Brosimum* phương sai bằng 0,9 lần trung bình, và với *Gustavia* là 96 lần. Tập F14 gọi trường hợp lớn này là [[overdispersion>|quá phân tán]].

## Làm gì với các cụm

- *Nhiều ô nhỏ thay cho ít ô lớn.* Năm mươi ô một mét ở năm mươi chỗ gặp nhiều cụm hơn, và nhiều khoảng trống hơn, so với hai ô năm nhân năm mét.
- *Dài và hẹp thay cho vuông.* Một dải cắt qua vài cụm, còn một ô vuông thì nằm trong một cụm hoặc nằm cạnh nó. Năm 1932 A. R. Clapham đếm hạ khô thảo, *Prunella vulgaris*, trên những mảnh đất một mét vuông. Trung bình là 24 với cả hai hình. Phương sai là 565 với ô vuông 1 m nhân 1 m, và 333 với dải 4 m nhân 25 cm (kể lại trong [@krebs2017]). Cái giá phải trả là mép dài hơn.
- *Nêu độ tản cùng với trung bình.* Hãy viết "2,6 cây trong một ô, các số đếm 0, 0, 12, 0, 1", để người đọc nào cũng thấy cái cụm. Thêm ô vuông thì đỡ dần, nhưng chậm: muốn [[standard-error>|sai số chuẩn]] còn một nửa, bạn cần số ô gấp khoảng bốn lần.

::: lab lab:l5-12-coins-on-a-grid (Đồng xu trên lưới ô) {kind=home kit=kitchen hazard=1 minutes=60 days=1 replicates=5 people=none control="một tấm vải thứ hai có cùng số đồng xu, rải ra khắp các ô"}
*Câu hỏi.* Một mẫu sáu ô trật con số thật bao xa, khi các đồng xu nằm thành cụm và khi chúng được rải ra?

*Dự đoán của bạn.* Bạn sẽ rút sáu trong 36 ô, năm lần trên mỗi tấm vải. Trên tấm vải nào năm câu trả lời của bạn khác nhau nhiều hơn?

::: safety
Đồng xu, cúc áo và hạt đậu có thể làm trẻ nhỏ ngạt thở. Hãy để chúng xa trẻ dưới ba tuổi và vật nuôi, và cuối buổi đếm chúng trở lại vào lọ. Sau đó rửa tay.
:::

*Bạn cần.* Bộ dụng cụ 0, nhà bếp: hai tấm vải hay hai tờ giấy kẻ 6 nhân 6 ô, khoảng 150 đồng xu, cúc áo hay hạt đậu khô, một con xúc xắc, hai tấm bìa, và một người bạn.

*Các bước.*

1. Hãy quay đi. Bạn của bạn đặt 72 đồng xu lên tấm vải A thành bốn chồng 18 đồng, mỗi chồng trong một ô. 32 ô còn lại để trống.
2. Trên tấm vải B, tấm đối chứng, bạn của bạn cũng đặt 72 đồng xu: một đồng ở 12 ô, hai đồng ở 12 ô và ba đồng ở 12 ô.
3. Bạn của bạn che cả hai tấm vải bằng bìa. Bạn không được biết tổng số, cũng không được biết tấm nào là tấm nào.
4. Ném xúc xắc hai lần, cho cột và cho hàng. Bạn của bạn nói con số trong ô ấy. Tiếp tục đến khi bạn có sáu ô khác nhau. Ghi mọi số 0.
5. Nhân trung bình của sáu ô với 36. Làm như vậy năm lần cho mỗi tấm vải.

*Từ các số đếm đến một câu trả lời.* Viết năm câu trả lời của mỗi tấm vải thành một hàng. Trên tấm B phần lớn các câu trả lời nằm giữa 60 và 84. Trên tấm A chỉ có vài câu trả lời có thể ra: không chồng nào thì được 0, một chồng thì được $36 \times 18 / 6 = 108$, và hai chồng thì được 216. Lí thuyết chờ đợi số 0 ở 47 trong 100 mẫu.

*Điều gì có thể sai.* Nét mặt của bạn mình có thể để lộ các chồng xu ở đâu.

*Tiếp theo.* Hãy để bạn của bạn đặt 72 đồng xu thành 24 chồng ba đồng. Bây giờ các câu trả lời giống tấm vải nào?
:::

::: check chk:l5-12-read-the-spread
Ba loài cây, mỗi loài trong tám ô vuông, với số liệu tự đặt. (a) 5, 4, 6, 5, 5, 4, 6, 5. (b) 0, 0, 21, 0, 0, 18, 1, 0. (c) 4, 7, 2, 6, 5, 3, 8, 5. Tất cả có trung bình 5. Loài nào mọc thành cụm, loài nào có lẽ đã được trồng, và loài nào có thể mọc ở bất cứ đâu?
:::

Nửa kia của một mẫu công bằng là bạn tìm trong bao lâu, và với bao nhiêu đôi mắt.
