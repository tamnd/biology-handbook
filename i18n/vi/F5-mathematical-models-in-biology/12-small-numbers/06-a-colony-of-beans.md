---
title: Một đàn hạt đậu
source: content/F5-mathematical-models-in-biology/12-small-numbers/06-a-colony-of-beans.md
source_hash: "f103a48b"
translator: agent:f5-ch12
reviewed_by: ""
---

Đặt bốn hạt đậu khô lên một tờ giấy. Đó là một đàn bốn con vật. Bây giờ hãy tung một đồng xu cho mỗi con. Mặt ngửa, con vật có một con non: đặt thêm một hạt đậu bên cạnh nó. Mặt sấp, nó chết: lấy hạt đậu đi. Sinh và chết dễ xảy ra như nhau, nên trung bình vẫn là bốn. Đàn của bạn có còn đó sau sáu vòng không?

::: lab lab:f5-12-coins-of-birth-and-death (Đồng xu sinh tử) {kind=home kit=kitchen hazard=1 minutes=50 replicates=10 people=none control="the mean of all ten colonies, which the model says stays at four, against each single colony"}
*Câu hỏi.* Mười đàn bắt đầu với bốn hạt đậu mỗi đàn. Ở mỗi vòng, mỗi hạt đậu có cùng xác suất trở thành hai hạt hoặc bị lấy đi. Sau sáu vòng có bao nhiêu đàn đã mất, và trung bình ra sao?

*Dự đoán của bạn.* Hãy viết ra hai con số: bao nhiêu trong mười đàn sẽ trống, và đàn lớn nhất sẽ có bao nhiêu hạt đậu.

::: safety
Hạt đậu khô và đồng xu có thể làm trẻ nhỏ hoặc vật nuôi bị hóc. Hãy đếm chúng trước và sau khi làm, và để chúng xa trẻ dưới bốn tuổi. Đừng ăn hạt đậu đã dùng, vì đậu đỏ sống làm người ta bị bệnh.
:::

*Bạn cần.* Khoảng 40 hạt đậu khô hoặc kẹp giấy, vài đồng xu cùng loại, giấy và bút.

*Các bước.*

1. Vẽ một vòng tròn trên giấy và đặt 4 hạt đậu vào đó. Đây là đàn 1 ở vòng 0.
2. Tung một đồng xu cho mỗi hạt đậu đang ở trong vòng tròn. Bạn có thể tung nhiều đồng xu cùng lúc rồi đếm mặt ngửa.
3. Với mỗi mặt ngửa, thêm một hạt đậu. Với mỗi mặt sấp, lấy đi một hạt. Với 4 hạt đậu và 1 mặt ngửa, còn lại 2 hạt.
4. Ghi con số vào bảng. Đó là vòng 1.
5. Làm sáu vòng. Nếu vòng tròn trống, ghi 0 cho mọi vòng còn lại. Số không là một cái bẫy.
6. Làm như vậy cho mười đàn. Hai người có thể chia việc, một người tung và một người ghi.

| Đàn | Vòng 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4 | | | | | | |
| 2 | 4 | | | | | | |
| Trung bình của mười đàn | 4 | | | | | | |

*Phân tích.* Vẽ mười đàn thành mười đường trên một đồ thị, số vòng theo chiều ngang và số hạt đậu theo chiều dọc. Vẽ trung bình của các vòng bằng một đường đậm. Đếm số đàn ở 0 sau vòng 6. Rồi tìm trung bình khi bỏ các đàn trống, và so nó với 4.

*Điều gì có thể sai.* Hạt đậu được thêm trong một vòng phải chờ đến vòng sau mới được tung xu. Đồng xu quay tròn trên bàn có thể thiên về một mặt, nên hãy tung nó lên.

*Dọn dẹp.* Đếm hạt đậu cho vào lọ, nhìn xuống gầm bàn, và rửa tay.

*Tiếp theo.* Bắt đầu với 1 hạt đậu, rồi với 12 hạt. Đàn nào bị mất thường hơn? Sau đó hãy đổi trò chơi: dùng xúc xắc thay cho đồng xu, và cho các mặt từ 1 đến 4 nghĩa là sinh.
:::

## Nên chờ đợi điều gì

Hãy dùng ý tưởng một bước của phần trước. Gọi $q$ là xác suất để dòng dõi của một hạt đậu đã mất sau một số vòng nhất định. Sau một vòng, nó là $1/2$. Với thêm một vòng, hãy nghĩ đến đồng xu đầu tiên. Sấp: dòng dõi đã mất. Ngửa: có hai hạt đậu, và cả hai dòng phải mất trong số vòng ít hơn một. Vậy

$$ q_\text{next} = \frac{1}{2} + \frac{1}{2}\,q^2 . $$ {#eq:f5-12-bean-line}

| Số vòng | Xác suất cho một hạt đậu | Xác suất cho bốn hạt đậu |
| --- | --- | --- |
| 1 | 0,500 | 0,06 |
| 2 | 0,625 | 0,15 |
| 3 | 0,695 | 0,23 |
| 4 | 0,742 | 0,30 |
| 5 | 0,775 | 0,36 |
| 6 | 0,800 | 0,41 |

Sau sáu vòng, xác suất là 0,41. Vậy khoảng 4 trong mười đàn của bạn sẽ trống. Hai hay sáu cũng không có gì bất ngờ, vì mười đàn cũng là một con số nhỏ.

Còn trung bình? Ở mỗi vòng, một đồng xu thêm 1 hoặc bớt 1, và điều đó thêm một phương sai bằng 1 cho mỗi hạt đậu trên bàn. Với trung bình 4 hạt đậu, phương sai là 24 sau sáu vòng. Độ lệch chuẩn của một đàn là $\sqrt{24} = 4.9$. Với trung bình của mười đàn, hãy chia cho $\sqrt{10}$, và ta được 1,5. Vậy hãy chờ đợi một trung bình giữa 2,5 và 5,5.

Nếu trung bình vẫn gần 4 và bốn đàn đã trống, sáu đàn kia phải có khoảng 7 hạt mỗi đàn. Một vị khách chỉ đếm các đàn còn sống sẽ nghĩ rằng hạt đậu sống rất tốt. Các đàn đã mất không để lại dấu vết.

::: check chk:f5-12-lab-visitor
Trong bài thực hành, mười đàn có tổng cộng 40 hạt đậu sau sáu vòng, và bốn đàn đã trống. Trung bình của các đàn còn lại là bao nhiêu? Vì sao đó không phải là dấu hiệu rằng chúng tốt hơn?
:::
