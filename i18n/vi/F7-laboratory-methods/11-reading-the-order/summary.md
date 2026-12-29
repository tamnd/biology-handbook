---
title: Tóm tắt
source: content/F7-laboratory-methods/11-reading-the-order/summary.md
source_hash: "1fd673f1"
translator: agent:f7-ch11
reviewed_by: ""
---

Ba cách biến thứ tự các chữ thành thứ nhìn được, và mỗi cách có điểm mù riêng: @fig:f7-11-summary đặt chúng cạnh nhau.

::: figure fig:f7-11-summary {fig=f7-11-summary width=1 alt="Một bảng, mỗi cách đọc trong ba cách có một hình nhỏ. Chuỗi dừng sớm: thấy độ dài các chuỗi, các vạch cuối dính nhau, và đọc mạch kia thì khắc phục được. Cụm: thấy màu ở mỗi vòng, các bản sao lệch nhịp, và thêm độ sâu thì khắc phục được. Một sợi: thấy dòng điện qua một lỗ, một dãy dài của một chữ bị sai, và một phương pháp thứ hai thì khắc phục được."}
:::

Một chữ dừng kết thúc chuỗi đang dài ra ở một chữ đã biết, và độ dài các chuỗi cho biết thứ tự. Đây là [giải trình tự Sanger]{.idx} (@def:f7-11-sanger; @sec:chains-that-stop-early).

Một màu thay cho một làn đưa mọi chuỗi vào một làn và đưa việc đọc vào máy tính. Các ngọn đồi về cuối nhập vào nhau, trước hết ở những hàng của một chữ (@sec:four-colours-in-a-row).

[Giải trình tự đoạn đọc ngắn]{.idx} đọc hàng triệu cụm cùng lúc, mỗi vòng một chữ và một bức ảnh (@def:f7-11-short-read; @mech:f7-11-rounds). Các mạch của một cụm bị lệch nhịp, nên các chữ cuối kém hơn. Một bức ảnh hỏng làm số lỗi của một vòng tăng gấp mười (@sec:a-million-short-reads).

[Giải trình tự đoạn đọc dài]{.idx} theo dõi một phân tử (@def:f7-11-long-read). Một sợi trong lỗ cho các bậc của dòng điện, và một dãy dài hơn chỗ hẹp thì không cho bậc nào. Một vòng tròn được đọc nhiều lần, và việc bỏ phiếu loại các lỗi ngẫu nhiên (@sec:one-long-thread-through-a-hole).

Đoạn đọc ngắn đổi chữ, đoạn đọc vòng tròn sót chữ trong các dãy, đoạn đọc qua lỗ mắc cả hai. Con số nào cũng có năm của nó (@sec:how-each-machine-goes-wrong).

[Độ sâu đọc]{.idx} là số chữ đã đọc chia cho số chữ có trong hệ gene (@def:f7-11-depth). Với một lỗi trong 100 chữ, ba đoạn đọc sai ở 3 chỗ trong 10 000, và ba mươi đoạn đọc hầu như không bao giờ sai, nếu các lỗi rơi ngẫu nhiên (@ex:f7-11-majority). Ở độ sâu $c$, trong trường hợp tốt nhất, một phần $e^{-c}$ không có đoạn đọc nào. Độ sâu không sửa được một lỗi mà mọi đoạn đọc cùng mắc, cũng không sửa được một chỗ mà các đoạn đọc không khớp (@sec:thirty-reads-over-one-letter).

Máy ảnh thấy một đám đông chứ không thấy một chữ (@sec:reading-dna-across-scales). Một khác biệt với hệ gene đã biết chưa phải là một đột biến (@sec:reading-dna-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| giải trình tự Sanger | @sec:chains-that-stop-early |
| giải trình tự đoạn đọc ngắn | @sec:a-million-short-reads |
| giải trình tự đoạn đọc dài | @sec:one-long-thread-through-a-hole |
| độ sâu đọc | @sec:thirty-reads-over-one-letter |

## Nhớ lại

::: check chk:f7-11-recall
1. Vì sao không chữ nào buộc được vào một chữ dừng?
2. Người đọc bắt đầu ở đầu nào của bản gel, và vì sao?
3. Trong phương pháp năm 1986, thứ gì thay chỗ cho bốn làn?
4. Vì sao một mạch trên mặt kính không đủ cho máy ảnh?
5. Hãy nêu hai cách một mạch bị lệch nhịp.
6. Vì sao lỗ nano đếm nhầm ở một hàng mười hai chữ T?
7. Một vòng tròn làm cho đoạn đọc chắc chắn hơn bằng cách nào?
8. Một bước giữ lại 90 phần trăm, và bước tiếp theo 50 phần trăm. Còn lại phần nào? (Chương 1.)
9. Một bản gel có vạch ở làn nhận nước thay cho DNA. Bạn làm gì với các làn khác? (Chương 2.)
10. Trong mỗi vòng chép, số mảnh tăng gấp đôi. Từ một mảnh, sau 5 vòng có bao nhiêu mảnh? (Chương 9.)
:::
