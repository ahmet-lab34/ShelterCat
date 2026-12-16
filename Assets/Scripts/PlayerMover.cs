using UnityEngine;

// Simple WASD (or arrow keys) mover for the player cube.
public class PlayerMover : MonoBehaviour
{
    [SerializeField] float speed = 5f;

    void Update()
    {
        Vector3 move = new Vector3(Input.GetAxisRaw("Horizontal"), 0, Input.GetAxisRaw("Vertical"));
        if (move.sqrMagnitude > 1f) move.Normalize();

        Vector3 p = transform.position + move * speed * Time.deltaTime;
        p.x = Mathf.Clamp(p.x, -9.5f, 9.5f);
        p.z = Mathf.Clamp(p.z, -9.5f, 9.5f);
        transform.position = p;
    }
}
