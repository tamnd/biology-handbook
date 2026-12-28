---
title: Hiệu ứng và khoảng của nó
source: content/F4-experiments-and-statistics/16-the-honest-report/04-the-effect-and-its-interval.md
source_hash: 0d1ab977
translator: agent:f4-ch16
reviewed_by: ""
---

Giả sử kế hoạch được giữ, phép thử công bằng, và nó cho kết quả có ý nghĩa. Bạn vẫn chưa nói điều mà người đọc muốn biết nhất. Một giá trị p trả lời một câu hỏi hẹp: ngẫu nhiên tự nó, không có hiệu ứng thật nào, có hiếm khi đi xa bằng dữ liệu của bạn không? Nó không nói hiệu ứng lớn đến đâu, và nó không nói bạn chắc về cỡ của hiệu ứng đến đâu. Một loại thuốc có thể hạ nhịp tim nửa nhịp mỗi phút mà vẫn cho một giá trị p tí hon trong một nghiên cứu đủ lớn. Nửa nhịp thì có ý nghĩa và vô dụng. Giá trị p không phân biệt được hai điều đó, vì cỡ không phải câu hỏi mà nó trả lời [@wasserstein2016].

Nên một báo cáo trung thực đưa thêm hai thứ bên cạnh giá trị p, cả hai đã gặp trước đó trong tập này. Thứ nhất là cỡ hiệu ứng: khác biệt lớn đến đâu, theo đơn vị của thứ bạn đã đo. Thuốc hạ nhịp tim 8 nhịp mỗi phút. Giống cây cho thêm 12 gam mỗi cây. Đây là con số cho người đọc biết hiệu ứng có đáng kể không, và nó là con số mà một giá trị p giấu đi. Để lên kế hoạch một nghiên cứu, Chương 15 đã chia khác biệt này cho độ trải. Trong một báo cáo, hãy đưa nó trước hết theo đơn vị bạn đã đo, vì đó là đơn vị mà người đọc đánh giá được. Thứ hai là khoảng tin cậy của Chương 8, dải mà hiệu ứng thật có thể nằm trong đó, với độ trải và cỡ mẫu đã cho. Thuốc hạ nhịp tim 8 nhịp mỗi phút, với một khoảng 95 phần trăm từ 2 đến 14.

@fig:f4-16-effect-interval cho thấy vì sao khoảng mang được cái mà giá trị p đánh rơi. Hãy đọc mỗi hiệu ứng so với đường không hiệu ứng. Một khoảng nằm hẳn về một phía của đường, và ngắn, nói rằng hiệu ứng có ở đó và nêu cỡ của nó mà ít còn nghi ngờ. Một khoảng ngắn ôm sát đường nói rằng hiệu ứng có ở đó nhưng nhỏ, điều mà một giá trị p có ý nghĩa tự nó sẽ tô vẽ thành một cú trúng đích. Một khoảng rộng chạy từ một hiệu ứng lớn lùi qua đường nói rằng nghiên cứu không phân định được, và cách đọc đúng là chưa cho thấy theo chiều nào, điều này không giống với đã cho thấy là không có. Đây là hiệu ứng bị bỏ sót của Chương 10, và khoảng là cách bạn thấy được nó, ở chỗ giá trị p chỉ nói không có ý nghĩa rồi im lặng.

::: figure fig:f4-16-effect-interval {fig=f4-16-effect-interval width=0.9 alt="Hai bảng so sánh một giá trị p trần trụi với một hiệu ứng và khoảng của nó. Bảng bên trái, có đầu đề chỉ mình giá trị p, cho thấy một dấu đứng duy nhất cắt qua một đường ngang, ghi p bằng 0,03 và đã vượt vạch, với một dấu hỏi phía trên và các chữ lớn đến đâu, chắc đến đâu. Bảng bên phải, có đầu đề hiệu ứng và khoảng của nó, vẽ ba kết quả thành các điểm có thanh ngang so với một đường chấm dọc ở chỗ không hiệu ứng. Kết quả thứ nhất, một hiệu ứng nhỏ gần đường với một thanh hẹp không chạm vào đường, ghi có ý nghĩa nhưng nhỏ. Kết quả thứ hai, một hiệu ứng lớn xa đường với một thanh hẹp, ghi có ý nghĩa và lớn. Kết quả thứ ba, một hiệu ứng lớn có thanh rộng kéo từ xa hẳn bên kia lùi qua đường, ghi không có ý nghĩa nhưng có thể lớn. Phía trên là các chữ lớn đến đâu và chắc đến đâu."}
Một giá trị p trần trụi so với một hiệu ứng có khoảng của nó. Ở bên trái, giá trị p chỉ cho bạn biết kết quả đã vượt vạch. Ở bên phải, mỗi hiệu ứng là một điểm có khoảng tin cậy, đọc so với đường không hiệu ứng. Hiệu ứng thứ nhất rõ nhưng nhỏ, hiệu ứng thứ hai rõ và lớn, còn hiệu ứng thứ ba có thể lớn nhưng nghiên cứu quá nhỏ để nói được. Giá trị p tự nó không tách được ba cái này.
:::

::: example ex:f4-16-two-studies (Cùng giá trị p, khác giá trị)
Hai nghiên cứu thử cùng một loại thuốc và mỗi nghiên cứu báo cáo một giá trị p là 0,03, nên cả hai đều vượt vạch. Nghiên cứu thứ nhất đo 1.000 bệnh nhân và thấy thuốc hạ huyết áp 1 milimét thủy ngân, với một khoảng 95 phần trăm từ 0,1 đến 1,9. Nghiên cứu thứ hai đo 40 bệnh nhân và thấy mức giảm 12 milimét thủy ngân, với một khoảng từ 1 đến 23. Hai giá trị p khớp nhau, vậy mà hai báo cáo nói những điều trái ngược. Báo cáo thứ nhất nói, khá chắc chắn, rằng hiệu ứng gần như quá nhỏ để đáng kể. Báo cáo thứ hai nói hiệu ứng có thể lớn nhưng nghiên cứu quá nhỏ để ghim nó xuống. Một người đọc chỉ thấy p bằng 0,03 cho mỗi nghiên cứu sẽ bỏ lỡ tất cả những điều này.
:::

Đó là lí do tập này đã bảo bạn, từ Chương 8 trở đi, đưa hiệu ứng và khoảng của nó trước rồi phép thử sau, và là lí do mỗi thanh sai số phải nói trong chú thích nó là gì. Một giá trị p là một cái cổng, không phải một phép đo. Nó cho bạn biết dữ liệu có khó khớp với không hiệu ứng đến mức đáng nhìn lại lần nữa hay không. Cỡ hiệu ứng và khoảng của nó mới là phép đo, và chúng là cái mà một nhóm khác cần để đánh giá kết quả của bạn, để so nó với kết quả của họ, và để gộp nó với những kết quả khác về sau. Cứ báo cáo giá trị p nếu bạn muốn, nhưng đừng bao giờ để nó một mình, và đừng bao giờ báo cáo như thể nó là cỡ của thứ bạn tìm thấy [@cohen1994].

::: check chk:f4-16-what-p-hides
Một báo cáo nói một cách xử lí có hiệu ứng có ý nghĩa thống kê, không kèm con số nào khác. Gọi tên hai điều người đọc vẫn chưa biết được, và nói con số nào sẽ cung cấp mỗi điều.
:::

::: check chk:f4-16-read-intervals
Hai cách xử lí đều cho kết quả có ý nghĩa. Cách thứ nhất có hiệu ứng 3 đơn vị với một khoảng từ 2,5 đến 3,5. Cách thứ hai có hiệu ứng 3 đơn vị với một khoảng từ 0,1 đến 5,9. Cả hai khoảng đều không chứa số không, nên cả hai đều có ý nghĩa. Nói khác biệt giữa hai khoảng cho bạn biết điều gì, và bạn sẽ tin kết quả nào hơn để hành động theo.
:::
